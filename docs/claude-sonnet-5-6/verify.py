"""Check Sonnet prompt counts, chart data, independent ranks and paired replays."""
import csv
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEW, OLD = MODELS = ("claude-sonnet-5.6", "claude-sonnet-5.5")
GROUPS = ("1", "2")


def read(name, *fields):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    index = {tuple(r[k] for k in fields): r for r in rows}
    check(len(index) == len(rows), f"Duplicate key in {name}")
    return index


def check(ok, label):
    if not ok:
        raise ValueError(label)


def references():
    prompts = read("prompts.csv", "model", "prompt")
    hist = read("distributions.csv", "number")
    check(len(prompts) == 72 and len(hist) == 355, "Study dimensions")
    bins = [hist[str(n),] for n in range(1, 356)]
    check([int(b["step"]) for b in bins] == list(range(355)), "Step bins")
    for n in range(1, 37):
        a, b = (prompts[m, str(n)] for m in MODELS)
        check(a["requested"] == b["requested"], f"Target on prompt {n}")
    for model, prefix, expected in [
        (NEW, "sonnet_56", (18, 10477, 10439, 32, 36, 0, 36, 623, 0, 120)),
        (OLD, "sonnet_55", (34, 10597, 10582, 3, 31, 19, 42, 985, 2, 177)),
    ]:
        rows = [prompts[model, str(n)] for n in range(1, 37)]
        for r in rows:
            check(
                int(r["analyzed"]) == min(int(r["returned"]), int(r["requested"])), "Length cap"
            )
        exact = sum(r["requested"] == r["returned"] for r in rows)
        totals = tuple(
            sum(int(r[k]) for r in rows)
            for k in (
                "returned",
                "analyzed",
                "starts_217",
                "count_217",
                "starts_187",
                "count_187",
                "ends_in_zero",
                "gap_0_20",
                "gap_21_50",
            )
        )
        check((exact, *totals) == expected, model + " prompt totals")
        values, first, steps = [
            [int(r[prefix + "_" + col]) for r in bins] for col in ("count", "openings", "steps")
        ]
        check(
            min(values + first + steps) >= 0 and all(x <= y for x, y in zip(first, values)),
            model + " bins",
        )
        check(sum(first) == 36 and sum(steps) == sum(values) - 36, model + " adjacent pairs")
        check(
            (
                sum(values),
                first[216],
                values[216],
                first[186],
                values[186],
                sum(values[9::10]),
                sum(steps[:21]),
                sum(steps[21:51]),
            )
            == totals[1:],
            model + " charts",
        )
        print(model, "analyzed picks, replies starting with 217:", sum(values), first[216])
    both = [
        n for n in range(1, 37) if all(prompts[m, str(n)]["starts_217"] == "1" for m in MODELS)
    ]
    check(both == [6, 14, 35], "Shared openings")


def independent():
    ranks = read("ranks.csv", "model", "group", "replies")
    benchmark = read("../benchmark-2026-12-22.csv", "group")
    check(len(ranks) == 12, "Four tests with three stages each")
    for model, group in product(MODELS, GROUPS):
        final = benchmark[model + ":group-" + group,]
        check(final["complete"] == "1" and final["expected_model"] == model, "Group label")
        col = "sonnet_56_rank" if model == NEW else "sonnet_55_rank"
        for n, k in enumerate(("rank_1_reply", "rank_2_replies", "rank_3_replies"), 1):
            r = ranks[model, group, str(n)]
            check(r[col] == final[k], (model, group, k))
            check(r["first_choice"] == model and r[col] == "1", "Independent winner")
        check(all(r[k] == final[k] for k in ("first_choice", "second_choice")), "Top two")
        if model == NEW:
            check(r["second_choice"] == "claude-fable-5.2", "Runner-up")
    print("Verified 12 ranking stages against the December 22 benchmark.")
    return ranks


def replays(ranks):
    keys = ("group", "reply_1", "reply_2", "reply_3")
    keep = read("replay.csv", *keys)
    drop = read("without-first.csv", *keys)
    check(
        keep.keys() == drop.keys() == set(product(GROUPS, MODELS, MODELS, MODELS)),
        "Combination keys",
    )
    for key, original in keep.items():
        trimmed = drop[key]
        group, *answers = key
        check(int(original["numbers_analyzed"]) - int(trimmed["numbers_analyzed"]) == 3, key)
        winner = NEW if answers.count(NEW) >= 2 else OLD
        for row in (original, trimmed):
            check(row["first_choice"] == winner, key)
            pair = [int(row[f"sonnet_{v}_rank"]) for v in ("56", "55")]
            scores = [float(row[f"sonnet_{v}_confidence_pct"]) for v in ("56", "55")]
            check(
                sorted(pair)[0] == 1
                and 2 <= max(pair) <= 88
                and MODELS[pair.index(1)] == winner,
                key,
            )
            check(
                all(0 <= s <= 100 for s in scores) and scores[pair.index(1)] == max(scores), key
            )
        if len(set(answers)) == 1:
            final = ranks[winner, group, "3"]
            check(
                all(
                    original[k] == final[k]
                    for k in (
                        "sonnet_56_rank",
                        "sonnet_55_rank",
                        "first_choice",
                        "second_choice",
                    )
                ),
                key,
            )
    score = "sonnet_56_confidence_pct"
    check(keep["2", NEW, OLD, NEW][score] == "99.7", "Set 2 middle reply")
    check(keep["1", OLD, NEW, NEW]["numbers_analyzed"] == "916", "Set 1 list length")
    cases = [(OLD, NEW, NEW), (NEW, OLD, NEW), (NEW, NEW, OLD), (NEW, NEW, NEW)]
    values = [(keep[("1",) + mix][score], drop[("1",) + mix][score]) for mix in cases]
    check(
        values == [("77.6", "65.7"), ("92.1", "89.4"), ("74.4", "67.7"), ("97.2", "97.1")],
        "Set 1 scores",
    )
    print("All 16 combinations kept the same winner after removing three opening picks.")


if __name__ == "__main__":
    references()
    replays(independent())
