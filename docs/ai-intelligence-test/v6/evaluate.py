"""Score one new model against the same eight prompts as the website study."""

import argparse
import json
from pathlib import Path

from verify import ROOT, all_boards, read, score


def evaluate(prompts, replies):
    boards = all_boards()
    unique = {}
    levels = []
    for sheet in prompts[:8]:
        name = sheet["sheet"]
        reply = replies.get(name)
        if isinstance(reply, list):
            reply = json.dumps(reply)
        if not isinstance(reply, str):
            raise TypeError(f"Expected a reply for {name}.")
        rows, ok = score(reply, [boards[pid] for pid in sheet["ids"]])
        if not ok:
            raise ValueError(
                f"{name} must contain eight UCI strings with move counts 1,1,2,2,1,1,1,1."
            )
        for row in rows:
            unique.setdefault(row["puzzle_id"], row)
        levels.append(
            [sum(r["correct"] for r in rows if r["level"] == i) for i in range(1, 5)]
        )
    hits = [
        sum(r["correct"] for r in unique.values() if r["level"] == i)
        for i in range(1, 5)
    ]
    return {
        "sheets": levels,
        "levels": hits,
        "total": sum(hits),
        "level1_nonzero": sum(s[0] > 0 for s in levels),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "file",
        type=Path,
        nargs="?",
        help="JSON object mapping mix-01 through mix-08 to answer arrays",
    )
    versions = parser.add_mutually_exclusive_group()
    versions.add_argument(
        "--prompts", action="store_true", help="Print the original eight mixed prompts"
    )
    versions.add_argument(
        "--site-prompts",
        action="store_true",
        help="Print the eight prompts used for Opus",
    )
    args = parser.parse_args()
    prompts = read(
        ROOT / ("opus-prompts.json" if args.site_prompts else "prompts.json")
    )
    if args.prompts or args.site_prompts:
        for s in prompts[:8]:
            print(s["sheet"], s["prompt"], "", sep="\n")
        return
    if not args.file:
        parser.error("Supply an answer file or --prompts")
    try:
        report = evaluate(prompts, read(args.file))
    except (TypeError, ValueError, AttributeError) as exc:
        parser.error(str(exc))
    for i, row in enumerate(report["sheets"], 1):
        print(f"mix-{i:02d}  {sum(row)}/8   L1 to L4", *row)
    print(
        "At least one Level 1 answer correct on",
        report["level1_nonzero"],
        "of 8 sheets",
    )
    for i, (hits, count) in enumerate(zip(report["levels"], (16, 9, 16, 16)), 1):
        print(f"Level {i}  {hits}/{count}  ({100 * hits / count:.2f}%)")
    print(f"Overall  {report['total']}/57")


if __name__ == "__main__":
    main()
