"""Check the archived sample from the decompressed CSV prefix. Requires chess==1.11.2."""

import argparse
import csv
import json
import random
from pathlib import Path

import chess

HERE = Path(__file__).resolve().parent


def candidate(row):
    moves = row["Moves"].split()
    rating = int(row["Rating"])
    themes = row["Themes"]
    if not (2150 <= rating <= 2350 or rating >= 2620):
        return None
    if (len(moves) < 6 or len(moves[1]) != 4 or "mate" in themes.split()
            or int(row["Popularity"]) < 90 or int(row["NbPlays"]) < 80
            or int(row["RatingDeviation"]) >= 95):
        return None
    board = chess.Board(row["FEN"])
    if not board.is_valid():
        return None
    board.push_uci(moves[0])
    if len(board.piece_map()) < 12 or board.is_check() or board.legal_moves.count() < 26:
        return None
    if rating >= 2620:
        move = chess.Move.from_uci(moves[1])
        if board.is_capture(move) or board.gives_check(move):
            return None
        return 4
    if "crushing" in themes and any(k in themes for k in ("fork", "pin", "deflection", "sacrifice")):
        return 3
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("prefix_csv", type=Path, help="CSV lines from bytes 0–8388607 of the compressed snapshot")
    args = parser.parse_args()
    pools = {3: [], 4: []}
    with args.prefix_csv.open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            level = candidate(row)
            if level:
                pools[level].append(row)
    boards = json.loads((HERE / "boards.json").read_text(encoding="utf-8"))
    prompts = json.loads((HERE / "prompts.json").read_text(encoding="utf-8"))
    rng = random.Random(20261230)
    for level, pool in pools.items():
        rng.shuffle(pool)
        observed = [boards[k]["source"] for p in prompts if not p["sheet"].startswith("remix-")
                    for k in p["ids"] if boards[k]["level"] == level]
        if observed != pool[:48]:
            raise SystemExit(f"Level {level} differs. Check the database snapshot and prefix length.")
        print(f"Level {level}: verified 48 sampled rows out of {len(pool)} candidates.")


if __name__ == "__main__":
    main()
