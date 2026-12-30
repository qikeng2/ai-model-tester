"""Recompute chess scores from unedited CLI final messages. Python 3.10+, offline."""

import argparse
import csv
from datetime import datetime
import json
import re
import runpy
from collections import Counter
from pathlib import Path
from itertools import combinations

HERE = Path(__file__).resolve().parent
CONFIGS = [
    ("codex", "gpt-6.3-astra", "GPT-6.3 Astra", "high"),
    ("codex", "gpt-6.3-astra", "GPT-6.3 Astra", "low"),
    ("codex", "gpt-6.2-astra", "GPT-6.2 Astra", "high"),
    ("dsh", "deepseek-flash", "DeepSeek V4.1 Flash", "high"),
    ("dsh", "deepseek-flash", "DeepSeek V4.1 Flash", "low"),
    ("dsh", "deepseek-flash", "DeepSeek V4.1 Flash", "off"),
]
FOLLOW_UP = [
    ("codex", "gpt-6.3-astra", "GPT-6.3 Astra", "high"),
    ("dsh", "deepseek-v4.1-flash-1214", "DeepSeek V4.1 Flash 1214 (Ant Digital)", "high"),
    ("dsh", "deepseek-v4.1-flash-1214", "DeepSeek V4.1 Flash 1214 (Ant Digital)", "low"),
    ("dsh", "deepseek-v4.1-flash-1214", "DeepSeek V4.1 Flash 1214 (Ant Digital)", "off"),
]
UCI = re.compile(r"[a-h][1-8][a-h][1-8][qrbn]?")


def read_csv(filename):
    with (HERE / filename).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load(filename):
    return json.loads((HERE / filename).read_text(encoding="utf-8"))


def build_prompt(ids, boards):
    lines = [
        "Solve all 8 chess puzzles in one reply. Do not search the web or use tools.",
        "Return only a JSON array of exactly 8 strings in puzzle order. Use lowercase UCI notation.",
    ]
    if any(len(boards[i]["solution_with_reply"].split()) == 1 for i in ids):
        lines.append('For mate in one, give one move, e.g. "a1a8".')
    if any(len(boards[i]["solution_with_reply"].split()) == 3 for i in ids):
        lines.append('For two moves, find your best first move, assume the stated opponent reply, then find your best next move. Return only your two moves in one string separated by a space, e.g. "e2e4 g1f3". Omit the opponent move.')
    for slot, pid in enumerate(ids, 1):
        row = boards[pid]
        solution = row["solution_with_reply"].split()
        task = ("Mate in one. " if len(solution) == 1 else
                f"Two moves. Opponent replies {solution[1]} after your first move. Starting FEN ")
        lines.append(f"{slot}. {task}{row['starting_fen']}")
    return "\n".join(lines)


def replay(boards, points):
    """Count unordered mixed sets, using the recorded answer once per board."""
    by_level = {i: [k for k, v in boards.items() if v["mixed_level"] == str(i)] for i in range(1, 5)}
    groups = [
        ([k for k in by_level[1] if boards[k]["theme"] == "Ladder mate"], 1),
        ([k for k in by_level[1] if boards[k]["theme"] == "Mate in 1"], 1),
        (by_level[2], 2),
        (by_level[3], 2),
        (["bbc6W", "nhMPv", "t60P9"], 1),
        (["7Ca0q", "rFXdD"], 1),
    ]
    assert [len(g) for g, _ in groups] == [8, 8, 9, 7, 3, 2]
    assert set(k for g, _ in groups for k in g) == set(boards)
    counts = Counter({0: 1})
    for group, n in groups:
        batch = Counter(sum(points[k] for k in subset) for subset in combinations(group, n))
        merged = Counter()
        for q, mult in counts.items():
            for v, freq in batch.items():
                merged[q+v] += mult * freq
        counts = merged
    total = sum(counts.values())
    assert total == 290304
    return dict(**{f"score_{k}": counts[k] for k in range(9)}, sets=total,
                mean=f"{sum(k*v for k,v in counts.items())/total:.4f}",
                perfect_pct=f"{100*counts[8]/total:.2f}")


def reconstruct(*, follow_up=False):
    settings = FOLLOW_UP if follow_up else CONFIGS
    data = read_csv("boards.csv")
    boards = {r["puzzle_id"]: r for r in data}
    previous = {r["puzzle_id"]: r for r in read_csv("archive-boards.csv")}
    assert len(data) == len(boards) == len({r["starting_fen"] for r in data}) == 37
    assert set(boards) == {k for k, v in previous.items() if v["level"] != "1"}
    assert Counter(b["mixed_level"] for b in data) == {"1": 16, "2": 9, "3": 7, "4": 5}
    for pid, board in boards.items():
        for field in ("starting_fen", "solution_with_reply", "origin", "follow_up_fen", "theme"):
            assert board[field] == previous[pid][field], (field, pid)
    prompts = load("prompts.json")
    assert [r["level"] for r in prompts] == [1, 1, 2, 3, 4]
    for idx, prompt in enumerate(prompts, 1):
        ids = prompt["ids"]
        assert idx == prompt["batch"] and len(ids) == len(set(ids)) == 8
        assert all(str(prompt["level"]) in boards[i]["single_levels"].split() for i in ids)
        assert prompt["prompt"] == build_prompt(ids, boards)
    counts = Counter(p for batch in prompts for p in batch["ids"])
    assert set(counts) == set(boards)
    assert {p for p, n in counts.items() if n > 1} == {"9A10G", "tiimh", "4GWC9"}

    old = {(r["model"], r["effort"], r["puzzle_id"]): int(r["score"])
           for r in read_csv("archive-attempts.csv")}
    partial = read_csv("interrupted.csv")
    assert [int(r["batch"]) for r in partial] == [3, 4, 5]
    for row in partial:
        assert row["model"] == "deepseek-flash" and row["effort"] == "high"
        assert row["status"] == "interrupted" and not any(row[k] for k in ("reply", "score", "usage"))
    if follow_up:
        for row in read_csv("follow-up/cutoffs.csv"):
            assert row["status"] == "max-tokens" and not (row["score"] or row["reply"])
            assert row["model"] == "deepseek-v4.1-flash-1214" and row["effort"] in ("high", "low")
            assert int(row["total_tokens"]) == sum(int(row[k]) for k in (
                "input_tokens", "output_tokens", "cache_read_tokens", "cache_write_tokens"))
        retries = Counter()
        session_retries = Counter()
        for row in read_csv("follow-up/retries.csv"):
            k = (row["model"], row["effort"], int(row["batch"]))
            assert k[0] == "deepseek-v4.1-flash-1214" and k[1] in {"high", "low"} and k[2] in range(1, 6)
            retries[k] += 1
            session_retries[k, row["session_created_utc"]] += 1
            assert session_retries[k, row["session_created_utc"]] == int(row["retry_number"]) and row["reason"] == "TRANSPORT"
            times = [datetime.fromisoformat(row[field].replace("Z", "+00:00"))
                     for field in ("session_created_utc", "failed_at_utc", "restarted_at_utc")]
            assert times[0] < times[1] < times[2]
            assert not any(row[field] for field in ("reply", "usage", "score"))
        old = {(r["model"], r["effort"], r["puzzle_id"]): int(r["score"])
               for r in read_csv("attempts.csv") if r["selected"] == "1"}
    runs = load("follow-up/runs.json" if follow_up else "runs.json")
    index = {(r["model"], r["effort"], r["batch"]): r for r in runs}
    unscored = {("deepseek-v4.1-flash-1214", "low", 4)} if follow_up else set()
    expected = {(m, e, p["batch"]) for _, m, _, e in settings for p in prompts}
    assert len(runs) == len(index) and set(index) == expected - unscored
    rows, summary, selected, replays = [], [], {}, []
    for cli, model, title, effort in settings:
        partial_setting = any((model, effort) == item[:2] for item in unscored)
        batch_scores = []
        unique_scores = {}
        input_tokens = output_tokens = 0
        for prompt in prompts:
            b = prompt["batch"]
            if (model, effort, b) in unscored:
                continue
            run = index[model, effort, b]
            assert run["cli"] == cli and run["tool_calls"] == 0
            assert run["version"] == {"codex": "0.180.0", "dsh": "0.2.2-rc.1"}[cli]
            if follow_up:
                assert run["route"] == ("Codex CLI" if cli == "codex" else "Ant Digital")
                assert run["transport_retries_across_attempts"] == retries[model, effort, b]
            usage = run["usage"]
            inp = usage["input_tokens" if cli == "codex" else "inputTokens"]
            out = usage["output_tokens" if cli == "codex" else "outputTokens"]
            assert inp > 0 and out > 0 and run["seconds"] > 0
            input_tokens += inp
            output_tokens += out
            answers = json.loads(run["reply"])
            assert isinstance(answers, list) and len(answers) == 8, (model, effort, b)
            score = 0
            for slot, (pid, answer) in enumerate(zip(prompt["ids"], answers), 1):
                solution = boards[pid]["solution_with_reply"].split()[::2]
                moves = answer.strip().lower().split()
                assert len(moves) == len(solution) and all(UCI.fullmatch(m) for m in moves), (pid, answer)
                hit = int(moves == solution)
                score += hit
                first = int(moves[0] == solution[0])
                played = " ".join(moves if first else moves[:1])
                key = (model, effort, pid)
                keep = int(not partial_setting and key not in selected)
                if not partial_setting:
                    selected.setdefault(key, played)
                unique_scores.setdefault(pid, hit)
                rows.append(dict(model=title, effort=effort, batch=b, level=prompt["level"],
                                 slot=slot, puzzle_id=pid, answer=answer, target=" ".join(solution),
                                 first_correct=first, score=hit, selected=keep, scored_moves=played))
            batch_scores.append(score)
        if partial_setting:
            assert len(unique_scores) == 32
            continue
        assert len(unique_scores) == 37
        mate = sum(v for p, v in unique_scores.items() if boards[p]["mixed_level"] == "1")
        total = sum(unique_scores.values())
        baseline = "DeepSeek V4.1 Flash" if follow_up and cli == "dsh" else title
        previous = {pid: old[baseline, effort, pid] for pid in unique_scores}
        gains = sum(v > previous[k] for k, v in unique_scores.items())
        losses = sum(v < previous[k] for k, v in unique_scores.items())
        assert sum(previous.values()) + gains - losses == total
        labels = ("first-pass", "follow-up") if follow_up else ("earlier", "single-reply")
        for source, scores in zip(labels, (previous, unique_scores)):
            source_title = baseline if source == "first-pass" else title
            replays.append(dict(model=source_title, effort=effort, source=source, **replay(boards, scores)))
        summary.append(dict(model=title, effort=effort, **{f"batch_{k}": v for k, v in enumerate(batch_scores, 1)},
                            mate_in_one=mate, two_move=total-mate, solved=total, boards=len(unique_scores),
                            earlier_solved=sum(previous.values()), gained=gains, lost=losses,
                            input_tokens=input_tokens, output_tokens=output_tokens))
    assert len(selected) == 37 * len(summary) and len(rows) == 8 * len(runs)
    if follow_up:
        return rows, summary, None, replays
    export = {
        "models": [dict(model=t, effort=e) for _, _, t, e in settings],
        "puzzles": [dict(id=pid, fen=row["starting_fen"], line=row["solution_with_reply"].split(),
                         moves=[selected[m, e, pid] for _, m, _, e in settings])
                    for pid, row in boards.items()],
    }
    hard = next(row for row in summary if row["model"] == "GPT-6.3 Astra" and row["effort"] == "high")
    assert hard["solved"] == 36 and hard["batch_5"] == 8 and hard["earlier_solved"] == 29
    assert [x["puzzle_id"] for x in rows if x["model"] == hard["model"]
            and x["effort"] == "high" and not x["score"]] == ["J8LXs"]
    assert boards["J8LXs"]["mixed_level"] == "3"
    return rows, summary, export, replays


def validate(filename, generated):
    expected = [{k: str(v) for k, v in r.items()} for r in generated]
    assert read_csv(filename) == expected, f"{filename} differs from the original responses"


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so checks are enabled")
    parser = argparse.ArgumentParser()
    parser.add_argument("--check-site", type=Path, help="also compare a local intelligence-retest.json")
    args = parser.parse_args()
    attempts, summary, export, replays = reconstruct()
    validate("attempts.csv", attempts)
    validate("summary.csv", summary)
    validate("mixed-replay.csv", replays)
    if args.check_site:
        assert json.loads(args.check_site.read_text(encoding="utf-8")) == export
    for row in summary:
        print(row["model"], row["effort"], row["solved"], "/", row["boards"])
    print("Verified 5 prompts, 30 final replies, 240 puzzle answers and 222 selected results.")
    attempts, summary, _, replays = reconstruct(follow_up=True)
    validate("follow-up/attempts.csv", attempts)
    validate("follow-up/summary.csv", summary)
    validate("follow-up/mixed-replay.csv", replays)
    for row in summary:
        print("Follow-up", row["model"], row["effort"], row["solved"], "/", row["boards"])
    print(f"Verified {len(attempts)//8} follow-up replies and {len(attempts)} answers.")
    runpy.run_path(str(HERE / "verify_archive.py"))
