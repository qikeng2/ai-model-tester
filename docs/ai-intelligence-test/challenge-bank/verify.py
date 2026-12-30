"""Offline verification and selection of the Codex chess candidate bank. Python 3.10+."""

import argparse
import csv
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
UCI = re.compile(r"[a-h][1-8][a-h][1-8][qrbn]?")
GPT = "gpt-6.3-astra"
FLASH = "deepseek-v4.1-flash-1214"
MODES = [("mix", GPT, "high"), ("remix", GPT, "high"), ("reserve", GPT, "high"),
         ("mix", GPT, "low"), ("mix", FLASH, "off")]


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def table(name):
    with (HERE / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def prompt(positions):
    levels = {p["level"] for p in positions}
    lines = [
        "Solve all 8 chess puzzles in one reply. Do not search the web or use tools.",
        "Return only a JSON array of exactly 8 strings in puzzle order. Use lowercase UCI notation.",
    ]
    if 1 in levels:
        lines.append('For mate in one, give one move, e.g. "a1a8".')
    if 2 in levels:
        lines.append('For two moves, find your best first move, assume the stated opponent reply, then find your best next move. Return only your two moves in one string separated by a space, e.g. "e2e4 g1f3". Omit the opponent move.')
    lines.append("For best move, give only your single best move from the position. No opponent reply is supplied.")
    for slot, p in enumerate(positions, 1):
        if p["level"] == 1:
            task = "Mate in one. "
        elif p["level"] == 2:
            task = f"Two moves. Opponent replies {p['line'][1]} after your first move. Starting FEN "
        else:
            task = "Best move. Starting FEN "
        lines.append(f"{slot}. {task}{p['fen']}")
    return "\n".join(lines)


def verify_positions(boards, legal):
    earlier = {p["puzzle_id"]: p for p in table("../boards.csv")}
    assert len(boards) == 121 and len({p["fen"].split()[0] for p in boards.values()}) == 121
    assert Counter(p["level"] for p in boards.values()) == {1: 16, 2: 9, 3: 48, 4: 48}
    for pid, p in boards.items():
        assert pid == p["id"]
        if p["level"] < 3:
            ref = earlier[pid]
            assert p["fen"] == ref["starting_fen"] and p["line"] == ref["solution_with_reply"].split()
            assert p["level"] == int(ref["mixed_level"])
            continue
        raw = p["source"]
        assert pid not in earlier and raw["PuzzleId"] == pid
        moves = raw["Moves"].split()
        assert len(moves) >= 6 and all(UCI.fullmatch(m) for m in moves)
        assert p["line"] == [moves[1]] and len(moves[1]) == 4
        assert int(raw["Popularity"]) >= 90 and int(raw["NbPlays"]) >= 80
        assert int(raw["RatingDeviation"]) < 95 and "mate" not in raw["Themes"].split()
        rating = int(raw["Rating"])
        if p["level"] == 3:
            assert 2150 <= rating <= 2350 and "crushing" in raw["Themes"]
            assert any(k in raw["Themes"] for k in ("fork", "pin", "deflection", "sacrifice"))
        else:
            assert rating >= 2620
        if legal:
            import chess

            board = chess.Board(raw["FEN"])
            assert board.is_valid()
            board.push_uci(moves[0])
            assert board.fen() == p["fen"] and not board.is_check()
            assert len(board.piece_map()) >= 12 and board.legal_moves.count() >= 26
            if p["level"] == 4:
                move = chess.Move.from_uci(moves[1])
                assert not board.is_capture(move) and not board.gives_check(move)
            for move in moves[1:]:
                board.push_uci(move)


def rebuild(legal=False):
    boards = read("boards.json")
    verify_positions(boards, legal)
    sheets = {s["sheet"]: s for s in read("prompts.json")}
    assert len(sheets) == len(read("prompts.json")) == 24
    coverage = defaultdict(list)
    for name, s in sheets.items():
        kind, number = name.split("-")
        assert kind in {"mix", "remix", "reserve"} and 1 <= int(number) <= 8
        assert len(s["ids"]) == len(set(s["ids"])) == 8
        pp = [boards[i] for i in s["ids"]]
        assert prompt(pp) == s["prompt"]
        levels = [p["level"] for p in pp]
        if kind == "reserve":
            assert levels == [3 if int(number) % 2 else 4] * 8
        else:
            assert levels == [1, 1, 2, 2, 3, 3, 4, 4]
        coverage[kind].extend(s["ids"])
    assert Counter(coverage["mix"]) == Counter(coverage["remix"])
    assert len(set(coverage["reserve"])) == 64
    assert not set(coverage["mix"]).intersection(coverage["reserve"])
    assert set(coverage["mix"] + coverage["reserve"]) == set(boards)
    for i in range(8):
        rotated = []
        for j, offset in enumerate([2, 4, 1, 3]):
            ids = sheets[f"mix-{(i + offset) % 8 + 1:02d}"]["ids"]
            rotated.extend(ids[2*j:2*j+2][::-1])
        assert rotated == sheets[f"remix-{i+1:02d}"]["ids"]
    raw = read("runs.json")
    runs = {(r["sheet"], r["model"], r["effort"]): r for r in raw}
    assert len(raw) == len(runs) == 8 * len(MODES)
    attempts, summary, by_id = [], [], defaultdict(list)
    for kind, model, effort in MODES:
        for i in range(1, 9):
            sheet = f"{kind}-{i:02d}"
            r = runs[sheet, model, effort]
            assert r["tool_calls"] == 0 and r["seconds"] > 0
            if model == GPT:
                assert r["cli"] == "codex" and r["version"] == "0.180.0"
                assert r["usage"]["output_tokens"] > 0
            else:
                assert r["cli"] == "dsh" and r["version"] == "0.2.2-rc.1"
                assert r["route"] == "Ant Digital" and r["usage"]["outputTokens"] > 0
            answers = json.loads(r["reply"])
            assert isinstance(answers, list) and len(answers) == 8
            score = 0
            valid_sheet = True
            for slot, (pid, answer) in enumerate(zip(sheets[sheet]["ids"], answers), 1):
                p = boards[pid]
                expected = p["line"][::2]
                moves = answer.strip().lower().split()
                valid = len(moves) == len(expected) and all(UCI.fullmatch(m) for m in moves)
                valid_sheet &= valid
                hit = int(moves == expected)
                score += hit
                row = dict(sheet=sheet, slot=slot, model=model, effort=effort, puzzle_id=pid,
                           level=p["level"], answer=answer, expected=" ".join(expected),
                           complete=int(valid), exact_match=hit)
                attempts.append(row)
                if model == GPT and effort == "high" and p["level"] > 2:
                    by_id[pid].append(row)
            summary.append(dict(sheet=sheet, model=model, effort=effort, matched=score,
                                valid_sheet=int(valid_sheet), output_tokens=r["usage"].get(
                                    "output_tokens", r["usage"].get("outputTokens"))))
    bank = []
    for pid, rows in sorted(by_id.items()):
        p = boards[pid]
        source = p["source"]
        assert len(rows) == (1 if rows[0]["sheet"].startswith("reserve-") else 2)
        assert all(r["complete"] for r in rows)
        hits = sum(r["exact_match"] for r in rows)
        bank.append(dict(puzzle_id=pid, level=p["level"], high_correct=hits, high_attempts=len(rows),
                         high_misses=len(rows)-hits, rating=source["Rating"], themes=source["Themes"],
                         target=p["line"][0], high_answer=rows[0]["answer"], sheet=rows[0]["sheet"],
                         second_answer=rows[-1]["answer"] if len(rows)==2 else "",
                         second_sheet=rows[-1]["sheet"] if len(rows)==2 else "",
                         fen=p["fen"], source_line=" ".join(source["Moves"].split()[1:]),
                         link=f"https://lichess.org/training/{pid}"))
    assert len(bank) == 96 and len(attempts) == 320
    return attempts, summary, bank


def check(name, rows):
    assert table(name) == [{k: str(v) for k, v in row.items()} for row in rows], name


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so checks are enabled.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--legal", action="store_true", help="also replay the 96 original lines with chess 1.11.2")
    parser.add_argument("--missed-twice", action="store_true", help="print IDs missed by Codex High on both sheets")
    args = parser.parse_args()
    attempts, summary, bank = rebuild(args.legal)
    check("attempts.csv", attempts)
    check("summary.csv", summary)
    check("bank.csv", bank)
    picker = (HERE / "picker.html").read_text(encoding="utf-8")
    payload = picker.split('<script type="application/json" id="bank">')[1].split('</script>')[0]
    assert json.loads(payload) == bank, "The offline picker differs from the scored bank"
    print("Verified 96 candidates, 24 prompts, 40 replies and 320 submitted answers.")
    if args.missed_twice:
        print(" ".join(row["puzzle_id"] for row in bank if row["high_misses"] == 2))
