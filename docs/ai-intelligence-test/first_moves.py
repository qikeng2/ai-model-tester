"""Count legal first moves consistent with each stated opponent response.

Optional dependency: chess==1.11.2. This is a legality check, with no engine evaluation.
"""

import csv
import sys
from pathlib import Path

import chess

here = Path(__file__).resolve().parent
with (here / "boards.csv").open(encoding="utf-8", newline="") as f:
    puzzles = list(csv.DictReader(f))

rows = []
for p in puzzles:
    line = p["solution_with_reply"].split()
    if len(line) == 1:
        continue
    first, reply, last = [chess.Move.from_uci(m) for m in line]
    board = chess.Board(p["starting_fen"])
    assert board.is_valid()
    legal = list(board.legal_moves)
    compatible = []
    for move in legal:
        board.push(move)
        if reply in board.legal_moves:
            compatible.append(move.uci())
        board.pop()
    assert first.uci() in compatible
    board.push(first)
    board.push(reply)
    assert last in board.legal_moves
    rows.append(dict(puzzle_id=p["puzzle_id"], mixed_level=p["mixed_level"],
                     opponent=reply.uci(), before=str(len(legal)), after=str(len(compatible)),
                     compatible_moves=" ".join(sorted(compatible))))
assert len(rows) == 21
if sys.argv[1:] == ["--csv"]:
    writer = csv.DictWriter(sys.stdout, fieldnames=rows[0], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
else:
    with (here / "first-move-options.csv").open(encoding="utf-8", newline="") as f:
        assert rows == list(csv.DictReader(f))
    print("Verified 21 boards. Unique compatible first moves on:",
          ", ".join(r["puzzle_id"] for r in rows if r["after"] == "1"))
