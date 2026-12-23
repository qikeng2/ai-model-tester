"""Recompute the paired summaries and cross-check the published tables."""

import csv
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
MODELS = ("opus", "sonnet")


def read(name, label=None):
    with (HERE / name).open(encoding="utf-8", newline="") as source:
        return [
            {key: value if key == label else int(value) for key, value in row.items()}
            for row in csv.DictReader(source)
        ]


def check(value, expected, label):
    if value != expected:
        raise ValueError(f"{label} expected {expected}, found {value}")
    print(label, value)


def counts(values):
    return (sum(x > 0 for x in values), values.count(0), sum(x < 0 for x in values))


def main():
    lengths = read("lengths.csv", "prompt")
    hist = read("distributions.csv")
    ranks = read("ranks.csv", "group")
    prompts = [row["prompt"] for row in lengths]
    if prompts != [f"query-{i:02d}" for i in range(1, 37)]:
        raise ValueError("Expected exactly one row for each of the 36 prompts")
    targets = [r["requested"] for r in lengths]
    check((min(targets), max(targets)), (218, 333), "Requested range")
    gaps = [r["opus"] - r["sonnet"] for r in lengths]
    check(counts(gaps), (31, 2, 3), "Opus longer, tied, Sonnet longer")
    check(median(gaps), 9.5, "Median paired difference")
    check((max(map(abs, gaps)), gaps[11]), (47, 47), "Largest gap and prompt 12")

    if any((r["number"], r["step"]) != (i + 1, i) for i, r in enumerate(hist)):
        raise ValueError("Histogram bins are out of order")
    check(len(hist), 355, "Bins per histogram")
    expected = {
        "opus": ((32, 3, 1), 7, 10582, (29, 12), (169, 90)),
        "sonnet": ((5, 18, 13), 0, 10439, (11, 32), (114, 82)),
    }
    for model in MODELS:
        totals, offset, size, examples, peak = expected[model]
        diff = [r[model] - r["requested"] for r in lengths]
        check(counts(diff), totals, model + " over, exact, under")
        check(median(diff), offset, model + " median signed difference")
        capped = sum(min(r[model], r["requested"]) for r in lengths)
        numbers = [r[model + "_count"] for r in hist]
        steps = [r[model + "_steps"] for r in hist]
        if min(numbers + steps) < 0:
            raise ValueError("Counts must be nonnegative")
        check(capped, size, model + " capped values")
        check(sum(numbers), capped, model + " frequency total")
        check(sum(steps), capped - len(lengths), model + " step total")
        check((numbers[149], numbers[3]), examples, model + " counts of 150 and 4")
        check((steps.index(max(steps)), max(steps)), peak, model + " peak step and count")

    groups = {
        f"claude-{model}-5.6:group-{i}": model
        for model in MODELS for i in (1, 2)
    }
    if set(row["group"] for row in ranks) != set(groups):
        raise ValueError("Unexpected evaluation groups")
    for group, model in groups.items():
        runs = [r for r in ranks if r["group"] == group]
        check([r["replies"] for r in runs], [1, 2, 3], group + " replies")
        for r in runs:
            a, b = r["opus_rank"], r["sonnet_rank"]
            if a == b or not (1 <= a <= 88 and 1 <= b <= 88):
                raise ValueError(f"Invalid ranks for {group}")
        check(runs[-1][model + "_rank"], 1, group + " recorded model rank")
    check([(r["opus_rank"], r["sonnet_rank"]) for r in ranks if r["replies"] == 3],
          [(1, 2), (1, 4), (3, 1), (4, 1)], "Final ranks in table order")
    check([r["sonnet_rank"] for r in ranks if r["group"] == "claude-opus-5.6:group-1"],
          [13, 2, 2], "Sonnet ranks in the first Opus group")


if __name__ == "__main__":
    main()
