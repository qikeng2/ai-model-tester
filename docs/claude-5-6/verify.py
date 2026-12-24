"""Recompute the paired summaries and cross-check the published tables."""

import csv
from itertools import product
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


def check_replays(ranks):
    ids = ("claude-opus-5.6", "claude-sonnet-5.6")
    originals = {r["group"]: r for r in ranks if r["replies"] == 3}
    with (HERE / "replay.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    combos = {(r["group"], r["reply_1"], r["reply_2"], r["reply_3"]): r for r in rows}
    if len(rows) != 16 or set(combos) != set(product(("1", "2"), ids, ids, ids)):
        raise ValueError("Expected eight different combinations per group")
    wins = [0] * 4
    for (group, *answers), row in combos.items():
        pair = [int(row[m + "_rank"]) for m in MODELS]
        scores = [float(row[m + "_confidence_pct"]) for m in MODELS]
        if (min(pair) != 1 or not 2 <= max(pair) <= 88
                or ids[pair.index(1)] != row["first_choice"]
                or not all(0 <= s <= 100 for s in scores)
                or scores[pair.index(1)] != max(scores)):
            raise ValueError(f"Invalid replay for group {group}, {answers}")
        wins[answers.count(ids[0])] += int(pair[0] == 1)
        if len(set(answers)) == 1:
            original = originals[answers[0] + ":group-" + group]
            check(pair, [original[m + "_rank"] for m in MODELS], "Original ranks")
    check(wins, [0, 1, 6, 2], "Opus wins by number of Opus replies")
    opus, sonnet = ids
    check([combos[k]["opus_confidence_pct"] for k in [
        ("2", opus, opus, sonnet), ("2", opus, sonnet, opus), ("1", opus, sonnet, sonnet)
    ]], ["58.5", "99.6", "46.0"], "Opus replay examples")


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
    # Under independent uniform draws, each ordered pair is equally likely.
    pairs = sum(r["opus_steps"] for r in hist)
    close = sum(abs(a - b) <= 20 for a in range(1, 356) for b in range(1, 356))
    check(round(pairs * close / 355**2, 2), 1182.84, "Expected gaps <= 20 under uniform draws")
    check(sum(r["opus_steps"] for r in hist if r["step"] <= 20), 0, "Observed Opus gaps <= 20")
    tens = [r for r in hist if r["number"] % 10 == 0]
    check(sum(r["opus_count"] > r["sonnet_count"] for r in tens), 35,
          "Multiples of ten picked more often by Opus")
    check(sum(r["opus"] for r in lengths), 10870, "Uncapped Opus numbers")
    check(sum(max(0, r["opus"] - r["requested"]) for r in lengths), 288,
          "Opus numbers above the requested lengths")
    for model, multiples, jumps in [("opus", 998, 308), ("sonnet", 623, 120)]:
        check(sum(r[model + "_count"] for r in tens), multiples,
              model + " numbers ending in zero")
        check(sum(r[model + "_steps"] for r in hist if 21 <= r["step"] <= 50),
              jumps, model + " jumps from 21 to 50")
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
    check_replays(ranks)


if __name__ == "__main__":
    main()
