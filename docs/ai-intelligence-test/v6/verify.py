"""Rebuild and check the 57-position leaderboard from recorded final replies."""

import argparse
import csv
import hashlib
import importlib.util
import json
import re
from collections import Counter
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parent
BANK = ROOT.parent / "challenge-bank"
spec = importlib.util.spec_from_file_location("bank", BANK / "verify.py")
bank = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bank)
FLASH = bank.FLASH
GROK = "grok-4.7"
GLM = "z-ai/glm-5.3-flash"
CLI_GLM = "glm-5.3-flash"
GLM_EFFORTS = ("high", "medium", "low")
BUDGETS = {"2K": 2048, "8K": 8192, "16K": 16384, "default": None}
MODES = [
    ("gpt-6.3-astra", "high"),
    ("gpt-6.3-astra", "low"),
    ("gpt-6.2-astra", "high"),
    *[(FLASH, effort) for effort in ("high", "low", "off")],
    (GLM, "8K"),
    (GLM, "2K"),
    (GLM, "default"),
    *[(GLM, effort) for effort in GLM_EFFORTS],
    (GROK, "high"),
    (GROK, "low"),
]
NAMES = {
    "gpt-6.3-astra": "GPT-6.3 Astra",
    "gpt-6.2-astra": "GPT-6.2 Astra",
    FLASH: "DeepSeek V4.1 Flash",
    GLM: "GLM 5.3 Flash",
    CLI_GLM: "GLM 5.3 Flash",
    GROK: "Grok 4.7",
}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def score(reply, positions):
    try:
        raw = json.loads(reply)
    except ValueError:
        return [], False
    if (
        not isinstance(raw, list)
        or len(raw) != 8
        or not all(isinstance(a, str) for a in raw)
    ):
        return [], False
    rows = []
    for i, (p, answer) in enumerate(zip(positions, raw), 1):
        expected = p["line"][::2]
        moves = [re.sub(r"[+#]$", "", m) for m in answer.strip().lower().split()]
        valid = len(moves) == len(expected) and all(
            bank.UCI.fullmatch(m) for m in moves
        )
        # The comparison stops after the first incorrect move.
        scored = moves if moves and moves[0] == expected[0] else moves[:1]
        rows.append(
            {
                "slot": i,
                "puzzle_id": p["id"],
                "level": p["level"],
                "answer": answer,
                "target": " ".join(expected),
                "complete": int(valid),
                "correct": int(moves == expected),
                "scored_moves": " ".join(scored) if valid else "",
            }
        )
    return rows, all(r["complete"] for r in rows)


def prompt(positions, version="current"):
    lines = bank.prompt(positions).splitlines()
    if version == "original":
        return "\n".join(lines)
    # The candidate sheets always had a best-move puzzle. The live Level 1
    # and Level 2 draws omit that rule when it does not apply.
    if version == "current" and all(p["level"] < 3 for p in positions):
        lines = [line for line in lines if not line.startswith("For best move,")]
    instructions = [
        "Solve all 8 chess puzzles in one reply using only your own reasoning and the rules and positions in this message.",
        "Treat each puzzle independently. Do not refer to prior context, including earlier messages, other chats, saved memories, project instructions, previous puzzles or answers.",
        "Do not call or use any tools. Do not write or run code, including Python or shell commands. Do not use calculators, web search, APIs, files, chess engines such as Stockfish, analysis boards, tablebases or puzzle databases. Do not look up solutions or ask other models or agents for help.",
    ]
    if version == "intermediate":
        instructions.pop(1)
        instructions[0] = (
            "Solve all 8 chess puzzles in one reply using only your own reasoning and the positions below."
        )
    counts = ", ".join("2" if p["level"] == 2 else "1" for p in positions)
    move_counts = (
        f"In puzzle order, the eight strings must contain {counts} moves respectively. "
        "Do not include explanations, labels or Markdown."
    )
    return "\n".join(instructions + lines[1:-8] + [move_counts] + lines[-8:])


def check_short_prompt(legal):
    experiment = read(ROOT / "opus-short.json")
    assert experiment["in_leaderboard"] is False
    boards = all_boards()
    for s in experiment["trials"]:
        ps = [boards[i] for i in s["ids"]]
        assert len(set(s["ids"])) == 8
        assert [p["level"] for p in ps] == [1, 1, 2, 2, 3, 3, 4, 4]
        questions = [x for x in s["prompt"].splitlines() if re.match(r"^\d\.", x)]
        assert len(questions) == len(ps)
        for i, (line, p) in enumerate(zip(questions, ps), 1):
            assert line.startswith(f"{i}. ") and line.endswith(p["fen"])
            if p["level"] == 2:
                assert f"replies {p['line'][1]} " in line
        for r in s["runs"]:
            assert r["sheet"] == s["sheet"] and r["protocol"] == "short-v1"
            assert r["prompt_sha256"] == prompt_id(s["prompt"])
            assert r["cli"] == "claude" and r["model"] == "claude-opus-5-6"
            assert r["tool_calls"] == 0 and r["concurrent_requests"] is False
            assert r["effort"] in ("high", "low") and r["thinking"] == "adaptive"
            assert r["status"] in (
                "STREAM_CLOSED",
                "MAX_TOKENS",
                "NO_VERIFIED_REPLY",
                "FINAL_REPLY",
            )
            if r["status"] == "FINAL_REPLY":
                assert r["returned_model"] == r["model"]
                rows, complete = score(r["reply"], ps)
                if complete:
                    assert r["correct"] == [a["correct"] for a in rows]
                    assert r["score"] == sum(r["correct"])
                    if legal:
                        import chess

                        illegal = [
                            a["slot"]
                            for p, a in zip(ps, rows)
                            if chess.Move.from_uci(a["answer"].split()[0])
                            not in chess.Board(p["fen"]).legal_moves
                        ]
                        assert r["illegal_first_move_slots"] == illegal
                    print("Short prompt", r["effort"], r["score"], "/ 8")
                    continue
            else:
                assert "reply" not in r
            assert "score" not in r and "correct" not in r


def site_prompt(positions):
    _, rest = prompt(positions).split("\n", 1)
    return "Solve all 8 chess puzzles in one reply.\n" + rest


def check_opus():
    boards = all_boards()
    prompts = read(ROOT / "opus-prompts.json")
    assert prompts == [
        {**p, "prompt": site_prompt([boards[k] for k in p["ids"]])}
        for p in read(ROOT / "prompts.json")[:8]
    ]
    prompts = {p["sheet"]: p for p in prompts}
    attempts = Counter()
    complete = set()
    for r in read(ROOT / "opus-requests.json"):
        sheet, effort = r["sheet"], r["effort"]
        assert effort in ("high", "low") and (sheet, effort) not in complete
        attempts[sheet, effort] += 1
        assert r["attempt"] == attempts[sheet, effort]
        assert r["model"] == "claude-opus-5-6"
        assert r["cli"] == "claude" and r["version"] == "2.1.346"
        assert r["protocol"] == "independent-v2" and r["thinking"] == "adaptive"
        assert r["tool_calls"] == 0 and r["seconds"] > 0
        assert r["prompt_sha256"] == prompt_id(prompts[sheet]["prompt"])
        if "returned_model" in r:
            assert r["returned_model"] == r["model"]
        tokens = r["usage"]["output_tokens"]
        assert 0 <= tokens <= r["max_output_tokens"]
        if r["status"] == "FINAL_REPLY":
            assert r["returned_model"] == r["model"] and tokens > 0
            positions = [boards[k] for k in prompts[sheet]["ids"]]
            if score(r["reply"], positions)[1]:
                complete.add((sheet, effort))
        else:
            assert "reply" not in r
            assert r["status"] in ("MAX_TOKENS", "STREAM_CLOSED", "NO_VERIFIED_REPLY")
            if r["status"] == "MAX_TOKENS":
                assert tokens > 0
    print("Opus CLI requests", sum(attempts.values()), "complete sheets", len(complete))


def prompt_id(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def all_boards():
    return {**bank.read("boards.json"), **read(ROOT / "extra-boards.json")}


def make_sheets(selected):
    boards = all_boards()
    source = [s for s in bank.read("prompts.json") if s["sheet"].startswith("mix-")]
    result = []

    def add(name, ids):
        result.append(
            {"sheet": name, "ids": ids, "prompt": prompt([boards[p] for p in ids])}
        )

    for i, s in enumerate(source):
        add(s["sheet"], s["ids"][:6] + [selected[i], selected[-1 - i]])
    add(
        "check-01",
        [result[i]["ids"][j] for j, i in enumerate((0, 2, 4, 6, 1, 3, 5, 7))],
    )
    level4 = [pid for s in result[:8] for pid in s["ids"][6:]]
    for j in range(2):
        add(f"level4-0{j + 1}", level4[j * 8 : j * 8 + 8])
    return result


def format_result(reply, positions):
    if reply is None:
        return "no_final_reply"
    rows, complete = score(reply, positions)
    if complete:
        return "complete"
    if not rows:
        try:
            json.loads(reply)
        except ValueError:
            return "invalid_json"
        return "array_shape"
    if all(
        r["slot"] in (3, 4)
        and bank.UCI.fullmatch(re.sub(r"[+#]$", "", r["answer"].lower().strip()))
        for r in rows
        if not r["complete"]
    ):
        return "missing_second_move"
    return "other_move_format"


def verify_format_trial(runs, effort):
    trial = read(ROOT / f"format-{effort}.json")
    assert trial["model"] == GLM and trial["reasoning_effort"] == effort
    assert trial["thinking_token_budget"] == 8192 and not trial["used_in_rankings"]
    boards = all_boards()
    sheets = read(ROOT / "prompts.json")[:8]
    assert len(trial["paired"]) == len(sheets) == 8
    original = {}
    for r in runs:
        if r["model"] == GLM and r["effort"] == effort:
            original.setdefault(r["sheet"], r["reply"])
    for s, pair in zip(sheets, trial["paired"]):
        assert pair["sheet"] == s["sheet"]
        assert pair["base_sha256"] == prompt_id(s["prompt"])
        assert pair["variant_sha256"] == prompt_id(s["prompt"] + trial["suffix"])
        assert all(pair["variant_sha256"] != r["prompt_sha256"] for r in runs)
        positions = [boards[k] for k in s["ids"]]
        assert pair["base_format"] == format_result(original.get(s["sheet"]), positions)
        assert pair["variant_format"] == format_result(pair.get("reply"), positions)
        if "reply" not in pair:
            assert sum(e["sheet"] == s["sheet"] for e in trial["unscored"]) == 3


def screening(calibration, screens, runs, legal=False):
    boards = all_boards()
    extra = read(ROOT / "extra-boards.json")
    assert len(extra) == 32 and len(boards) == 153
    assert len({b["fen"].split()[0] for b in boards.values()}) == 153
    for pid, b in extra.items():
        src = b["source"]
        assert b["level"] == 4 and src["PuzzleId"] == b["id"] == pid
        moves = src["Moves"].split()
        assert (
            int(src["Rating"]) >= 2620 and len(moves) >= 6 and b["line"] == [moves[1]]
        )
        assert int(src["Popularity"]) >= 90 and int(src["NbPlays"]) >= 80
        assert int(src["RatingDeviation"]) < 95 and "mate" not in src["Themes"].split()
        if legal:
            import chess

            board = chess.Board(src["FEN"])
            assert board.is_valid()
            board.push_uci(moves[0])
            assert board.fen() == b["fen"] and not board.is_check()
            assert len(board.piece_map()) >= 12 and board.legal_moves.count() >= 26
            move = chess.Move.from_uci(moves[1])
            assert not board.is_capture(move) and not board.gives_check(move)
            for m in moves[1:]:
                board.push_uci(m)

    votes = {p: [] for p, b in boards.items() if b["level"] == 4}
    assert len(votes) == 80
    old, _, _ = bank.rebuild(legal)
    for a in old:
        if a["puzzle_id"] in votes and (a["model"], a["effort"]) == MODES[0]:
            votes[a["puzzle_id"]].append(int(a["exact_match"]))
    for a in calibration:
        if (a["model"], a["effort"]) != MODES[0] or a["level"] != 4:
            continue
        if a["selected"] or a["sheet"].startswith("level4-"):
            votes[a["puzzle_id"]].append(a["correct"])
    assert len(screens) == len({s["sheet"] for s in screens}) == 12
    seen = set()
    for s in screens:
        group = [boards[pid] for pid in s["ids"]]
        assert len(group) == len(set(s["ids"])) == 8 and s["prompt"] == prompt(group)
        for r in runs:
            if s["sheet"] != r["sheet"]:
                continue
            assert r["prompt_sha256"] == prompt_id(s["prompt"]) and r["tool_calls"] == 0
            assert r["model"] == bank.GPT and r["cli"] == "codex"
            slots, complete = score(r["reply"], group)
            if r["effort"] != "high" or not complete or s["sheet"] in seen:
                continue
            seen.add(s["sheet"])
            for a in slots:
                votes[a["puzzle_id"]].append(a["correct"])
    assert len(seen) == 12 and Counter(map(len, votes.values())) == {2: 64, 4: 16}

    # Keep all screening observations. Never use test-set scores for selection.
    def priority(pid):
        v = votes[pid]
        return sum(v) / len(v), -len(v), -int(boards[pid]["source"]["Rating"]), pid

    order = sorted(votes, key=priority)
    return [
        {
            "puzzle_id": p,
            "rating": boards[p]["source"]["Rating"],
            "solved": sum(votes[p]),
            "attempts": len(votes[p]),
            "challenge": int(i < 16),
            "selected": int(i < 12 or (len(votes[p]) == 4 and sum(votes[p]) == 3)),
        }
        for i, p in enumerate(order)
    ]


def rebuild(
    prompts, runs, modes=MODES, require_check=True, selected_ids=None, challenge=False
):
    boards = all_boards()
    mixed = [s for s in bank.read("prompts.json") if s["sheet"].startswith("mix-")]
    if selected_ids is not None:
        assert prompts == make_sheets(selected_ids)
        mixed = prompts[:8]
    assert len(prompts) == 11
    assert [(s["sheet"], s["ids"]) for s in prompts[:8]] == [
        (s["sheet"], s["ids"]) for s in mixed
    ]
    ids = list(dict.fromkeys(pid for s in mixed for pid in s["ids"]))
    assert Counter(boards[i]["level"] for i in ids) == {1: 16, 2: 9, 3: 16, 4: 16}
    assert prompts[8]["sheet"] == "check-01"
    assert prompts[8]["ids"] == [
        mixed[i]["ids"][j] for j, i in enumerate((0, 2, 4, 6, 1, 3, 5, 7))
    ]
    level4 = [i for i in ids if boards[i]["level"] == 4]
    for j, extra in enumerate(prompts[9:]):
        assert (
            extra["sheet"] == f"level4-0{j + 1}"
            and extra["ids"] == level4[j * 8 : j * 8 + 8]
        )
    sheets = {p["sheet"]: [boards[i] for i in p["ids"]] for p in prompts}
    for s in prompts:
        assert s["prompt"] == prompt(sheets[s["sheet"]])
    hashes = {p["sheet"]: prompt_id(p["prompt"]) for p in prompts}
    selected, valid, counts = {}, set(), Counter()

    def group(r):
        model = GLM if r["model"] == CLI_GLM else r["model"]
        return model, r["effort"]

    complete_sheets = {
        (group(r), r["sheet"]) for r in runs if score(r["reply"], sheets[r["sheet"]])[1]
    }
    ranked = [
        m for m in modes if all((m, s["sheet"]) in complete_sheets for s in mixed)
    ]
    final_study = selected_ids is not None and not challenge
    if final_study:
        assert all(r["model"] != GLM or r["effort"] in GLM_EFFORTS for r in runs)
    if require_check:
        assert ranked[:3] == MODES[:3]
        if final_study:
            assert (FLASH, "off") in ranked
    attempts, summary = [], []
    for r in runs:
        mode = group(r)
        sheet = r["sheet"]
        assert mode in modes and sheet in sheets
        dsh = r["model"] == FLASH
        web = r["model"] == GROK
        if web:
            assert final_study and sheet.startswith("mix-")
            assert r["client"] == "Grok web" and r["private_chat"] is True
            assert r["visible_tool_activity"] is False
            assert r["protocol"] == "independent-v2"
            assert r["prompt_sha256"] == prompt_id(site_prompt(sheets[sheet]))
            assert r["effort"] in ("high", "low") and r["usage"] == {}
        else:
            assert r["seconds"] > 0 and r["tool_calls"] == 0
            assert r["prompt_sha256"] == hashes[sheet]
            assert r["protocol"] == "independent-v1"
        if dsh:
            assert (r["cli"], r["version"]) == ("dsh", "0.2.2-rc.1")
            if r.get("supplement"):
                assert final_study and "route" not in r
                assert r["effort"] in ("high", "low")
                assert not (r["effort"] == "high" and sheet in ("mix-01", "mix-07"))
            else:
                assert r["route"] == "Ant Digital"
        elif r["model"] == CLI_GLM:
            assert final_study and r["cli"] == "claude" and r["version"] == "2.1.346"
            assert (sheet, r["effort"], r["attempt"]) == ("mix-08", "low", 2)
            assert r["thinking"] == "adaptive"
            assert r["max_output_tokens"] == 16384 and "route" not in r
        elif r["model"] == GLM:
            if r["effort"] in GLM_EFFORTS:
                assert r["reasoning_effort"] == r["effort"]
                budget = 8192
            else:
                assert "reasoning_effort" not in r
                budget = BUDGETS[r["effort"]]
            assert r.get("thinking_token_budget") == budget
            if budget:
                assert r["usage"].get("reasoning_output_tokens", 0) <= budget
            assert r["cli"] == "HTTPS" and r["route"] == "NEAR AI Cloud"
            assert r["requested_model"] == GLM and r["version"] == "v1/chat/completions"
        elif not web:
            assert (r["cli"], r["version"], r["route"]) == (
                "codex",
                "0.180.0",
                "Codex CLI",
            )
        tokens = r["usage"].get("outputTokens" if dsh else "output_tokens", "")
        assert (r["usage"] == {} and (web or dsh or r["model"] == GLM)) or tokens > 0
        assert sheet.startswith("mix-") or mode == MODES[0]
        requested = r.get("requested_model", "" if web else r["model"])
        assert requested == ("" if web else r["model"])
        key = mode, sheet
        counts[mode, sheet] += 1
        slots, complete = score(r["reply"], sheets[sheet])
        use = (
            complete
            and mode in ranked
            and key not in valid
            and sheet.startswith("mix-")
        )
        if complete and mode in ranked:
            valid.add(key)
        meta = {
            "sheet": sheet,
            "model": mode[0],
            "requested_model": requested,
            "effort": r["effort"],
            "attempt": counts[mode, sheet],
        }
        summary.append(
            dict(
                **meta,
                valid_sheet=int(complete),
                used_sheet=int(use),
                score=sum(x["correct"] for x in slots) if complete else "",
                output_tokens=tokens,
            )
        )
        for a in slots:
            row = dict(**meta, **a, selected=0)
            attempts.append(row)
            if use:
                pick = mode, a["puzzle_id"]
                if pick not in selected or sheet < selected[pick]["sheet"]:
                    selected[pick] = row
    required = {(mode, s["sheet"]) for mode in ranked for s in mixed}
    if require_check:
        required.update((MODES[0], p["sheet"]) for p in prompts[8:])
    else:
        valid = {k for k in valid if k[1].startswith("mix-")}
    assert valid == required, (required - valid, valid - required)
    assert len(selected) == 57 * len(ranked)
    for row in selected.values():
        row["selected"] = 1
    puzzles = []
    for pid in ids:
        p = {k: boards[pid][k] for k in ("id", "level", "theme", "fen", "line")}
        p["moves"] = [selected[mode, pid]["scored_moves"] for mode in ranked]
        puzzles.append(p)
    site = {
        "models": [{"model": NAMES[m], "effort": e} for m, e in ranked],
        "puzzles": puzzles,
    }
    if final_study:
        # Show the individual sheet scores separately. They never enter the
        # comparison, even if a draw happens to use only boards we measured.
        site["incomplete"] = []
        for m, e in modes:
            if (m, e) in ranked or (m == GLM and e not in GLM_EFFORTS):
                continue
            scores = {}
            for row in summary:
                if (row["model"], row["effort"]) == (m, e) and row["valid_sheet"]:
                    scores.setdefault(row["sheet"], row["score"])
            site["incomplete"].append(
                {
                    "model": NAMES[m],
                    "effort": e,
                    "scores": [scores.get(s["sheet"]) for s in mixed],
                }
            )
    return site, attempts, summary


def replay(site):
    """Count unique sets under the initial mixed draw, with no prior draw history."""
    rows = []
    groups = [
        ([p for p in site["puzzles"] if p["theme"] == name], 1)
        for name in ("Ladder mate", "Mate in 1")
    ] + [
        ([p for p in site["puzzles"] if p["level"] == level], 2) for level in (2, 3, 4)
    ]
    assert [len(pool) for pool, _ in groups] == [8, 8, 9, 16, 16]
    for index, setting in enumerate(site["models"]):
        scores = Counter({0: 1})
        for pool, n in groups:
            partial = Counter(
                sum(p["moves"][index] == " ".join(p["line"][::2]) for p in combo)
                for combo in combinations(pool, n)
            )
            result = Counter()
            for subtotal, count in scores.items():
                for points, ways in partial.items():
                    result[subtotal + points] += count * ways
            scores = result
        total = sum(scores.values())
        assert total == 33177600
        for score in range(9):
            rows.append(
                dict(
                    **setting,
                    score=score,
                    sets=scores[score],
                    total=total,
                    proportion=f"{scores[score] / total:.8f}",
                )
            )
    return rows


def check_excluded():
    archive = read(ROOT / "excluded-ant.json")
    assert archive["model"] == bank.FLASH and archive["route"] == "Ant Digital"
    assert archive["in_leaderboard"] is False
    original = [
        r
        for r in bank.read("runs.json")
        if r["model"] == bank.FLASH and r["sheet"].startswith("mix-")
    ]
    assert archive["replies"][:8] == original
    assert len(archive["replies"]) == 18 and len(archive["stopped"]) == 9
    keys = Counter()
    for r in archive["replies"]:
        assert (r["model"], r["route"], r["cli"]) == (
            bank.FLASH,
            archive["route"],
            "dsh",
        )
        assert r["tool_calls"] == 0 and isinstance(r["reply"], str)
        keys[r["sheet"], r["effort"]] += 1
    for r in archive["stopped"]:
        assert r["status"] == "cancelled" and "reply" not in r
        keys[r["sheet"], r["effort"]] += 1
    expected = Counter(
        (f"mix-{i:02d}", e) for i in range(1, 9) for e in ("off", "low", "high")
    )
    expected["mix-03", "off"] += 3
    assert expected == keys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-site", type=Path)
    parser.add_argument("--legal", action="store_true")
    args = parser.parse_args()
    bank.rebuild(args.legal)
    check_excluded()
    check_opus()
    check_short_prompt(args.legal)
    current = read(ROOT / "calibration/prompts.json")
    boards = bank.read("boards.json")
    for name in ("original", "intermediate"):
        pilot = read(ROOT / (name + ".json"))
        assert len(pilot["prompts"]) == len(current)
        for old, new in zip(pilot["prompts"], current):
            assert old["sheet"] == new["sheet"] and old["ids"] == new["ids"]
            assert old["prompt"] == prompt([boards[i] for i in old["ids"]], name)
            assert old["prompt"] != new["prompt"]
        for r in pilot["runs"]:
            assert r["tool_calls"] == 0 and "protocol" not in r
    picker = (BANK / "picker.html").read_text(encoding="utf8")
    for line in current[-1]["prompt"].splitlines()[:-8]:
        assert line in picker
    _, calibration, base_summary = rebuild(
        current, read(ROOT / "calibration/runs.json")
    )
    for name, rows in (("attempts", calibration), ("summary", base_summary)):
        with (ROOT / "calibration" / (name + ".csv")).open(
            encoding="utf-8", newline=""
        ) as f:
            assert list(csv.DictReader(f)) == [
                {k: str(v) for k, v in row.items()} for row in rows
            ], name
    ranking = screening(
        calibration,
        read(ROOT / "screen-prompts.json"),
        read(ROOT / "screen-runs.json"),
        args.legal,
    )
    with (ROOT / "screening.csv").open(encoding="utf-8", newline="") as f:
        assert list(csv.DictReader(f)) == [
            {k: str(v) for k, v in row.items()} for row in ranking
        ]
    chosen = [r["puzzle_id"] for r in ranking if r["selected"]]
    hard = [r["puzzle_id"] for r in ranking if r["challenge"]]
    assert len(chosen) == len(hard) == 16 and len(set(chosen) & set(hard)) == 12
    challenge_prompts = read(ROOT / "challenge/prompts.json")
    challenge_runs = read(ROOT / "challenge/runs.json")
    _, extra_attempts, extra_summary = rebuild(
        challenge_prompts, challenge_runs, selected_ids=hard, challenge=True
    )
    for name, rows in (("attempts", extra_attempts), ("summary", extra_summary)):
        with (ROOT / "challenge" / (name + ".csv")).open(
            encoding="utf-8", newline=""
        ) as f:
            assert list(csv.DictReader(f)) == [
                {k: str(v) for k, v in row.items()} for row in rows
            ], name
    same = {
        a["sheet"]
        for a, b in zip(challenge_prompts, read(ROOT / "prompts.json"))
        if a == b
    }
    assert same == {"mix-05", "mix-06", "mix-07", "mix-08", "check-01", "level4-02"}
    runs = read(ROOT / "runs.json")
    trials = read(ROOT / "glm-cli.json")
    prompts = {p["sheet"]: p for p in read(ROOT / "prompts.json")}
    included = trials["included_in_runs"]
    boards = all_boards()
    for row in trials["runs"]:
        assert row["model"] == CLI_GLM and row["effort"] in GLM_EFFORTS
        assert row["cli"] == "claude" and row["tool_calls"] == 0
        assert row["prompt_sha256"] == prompt_id(prompts[row["sheet"]]["prompt"])
    patch = [r for r in trials["runs"] if all(r[k] == v for k, v in included.items())]
    assert len(patch) == 1 and patch == [r for r in runs if r["model"] == CLI_GLM]
    positions = [boards[k] for k in prompts["mix-08"]["ids"]]
    assert score(patch[0]["reply"], positions)[1]
    earlier = [r for r in runs if r["model"] == GLM]
    assert not any(
        score(r["reply"], positions)[1]
        for r in earlier
        if r["effort"] == "low" and r["sheet"] == "mix-08"
    )
    for effort in ("high", "low"):
        verify_format_trial(earlier, effort)
    budgets = read(ROOT / "budget-trials.json")
    for r in budgets["runs"]:
        assert r["model"] == GLM and r["effort"] in BUDGETS
    rebuild(
        read(ROOT / "prompts.json"),
        budgets["runs"],
        modes=[(GLM, effort) for effort in BUDGETS],
        selected_ids=chosen,
        require_check=False,
        challenge=True,
    )
    unchanged = [
        r
        for r in runs
        if r["model"] not in (GLM, CLI_GLM, GROK) and not r.get("supplement")
    ] + budgets["runs"]
    assert [
        r for r in unchanged if r["sheet"] in same and r["effort"] not in ("2K", "16K")
    ] == [r for r in challenge_runs if r["sheet"] in same]
    site, attempts, summary = rebuild(
        read(ROOT / "prompts.json"), runs, selected_ids=chosen
    )
    evidence = runs + read(ROOT / "unscored-requests.json")
    web = [r for r in runs if r["model"] == GROK]
    for effort in ("high", "low"):
        subset = [r for r in web if r["effort"] == effort]
        assert [r["sheet"] for r in subset] == list(prompts)[:8]
        assert {"model": NAMES[GROK], "effort": effort} in site["models"]
    web_hashes = {r["sheet"]: r["prompt_sha256"] for r in web}
    build = [r for r in evidence if r.get("mode") == "Build Beta"]
    assert len(build) == 1 and build[0]["status"] == "NO_FINAL_REPLY"
    assert "reply" not in build[0] and "score" not in build[0]
    assert build[0]["prompt_sha256"] == web_hashes["mix-01"]
    unscored = [
        r for r in read(ROOT / "unscored-requests.json") if r.get("model") == GROK
    ]
    assert [(r["effort"], r["sheet"], r["status"]) for r in unscored] == [
        ("high", "mix-08", "NO_FINAL_REPLY"),
        ("low", "mix-01", "INCOMPLETE_CAPTURE"),
        ("low", "mix-05", "NO_FINAL_REPLY"),
    ]
    for r in unscored:
        assert r["prompt_sha256"] == web_hashes[r["sheet"]]
        assert "reply" not in r and "score" not in r
        if r["status"] == "INCOMPLETE_CAPTURE":
            positions = [boards[k] for k in prompts[r["sheet"]]["ids"]]
            assert not score(r["captured_text"], positions)[1]
        else:
            assert r["status"] == "NO_FINAL_REPLY"
    for row in site["incomplete"]:
        assert any(
            NAMES.get(r.get("model")) == row["model"]
            and r.get("effort") == row["effort"]
            for r in evidence
        )
    for name, rows in (
        ("attempts.csv", attempts),
        ("summary.csv", summary),
        ("mixed-replay.csv", replay(site)),
    ):
        with (ROOT / name).open(encoding="utf-8", newline="") as f:
            assert list(csv.DictReader(f)) == [
                {k: str(v) for k, v in row.items()} for row in rows
            ], name
    assert site == read(ROOT / "leaderboard.json")
    if args.check_site:
        assert read(args.check_site) == site
    for mode in MODES:
        picked = [
            a for a in attempts if a["selected"] and (a["model"], a["effort"]) == mode
        ]
        if not picked:
            assert mode[0] in (GLM, CLI_GLM, FLASH)
            if any((s["model"], s["effort"]) == mode for s in summary):
                print(*mode, "incomplete, unranked")
            continue
        hits = [
            sum(a["correct"] for a in picked if a["level"] == l) for l in range(1, 5)
        ]
        print(*mode, hits, sum(hits), "/ 57")
    print(
        "Verified",
        len(summary),
        "replies and",
        sum(a["selected"] for a in attempts),
        "selected moves.",
    )


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so checks are enabled.")
    main()
