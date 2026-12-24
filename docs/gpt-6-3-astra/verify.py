"""Run python verify.py beside the four Astra CSV files. No dependencies."""

import csv
from itertools import product
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODELS = ("gpt-6.3-astra", "gpt-6.2-astra")
EFFORTS = ("low", "xhigh", "max")


def read(name):
    with (HERE / name).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def check(actual, expected, label):
    if actual != expected:
        raise ValueError(f"{label} expected {expected}, found {actual}")


def references():
    rows = read("replies.csv")
    hist = read("distributions.csv")
    check([(r["effort"], int(r["prompt"])) for r in rows],
          list(product(EFFORTS, range(1, 37))), "Matched prompts")
    check([(int(r["number"]), int(r["step"])) for r in hist],
          list(zip(range(1, 356), range(355))), "Histogram bins")
    check(sum(r["gpt63_returned"] == r["gpt62_returned"] for r in rows), 98, "Ties")
    paired = {(r["effort"], r["prompt"]): r for r in rows}
    for model, expected in [("gpt63", (19, 6, 11)), ("gpt62", (24, 9, 3))]:
        field = model + "_gap_0_20"
        delta = [int(paired["max", str(i)][field]) - int(paired["xhigh", str(i)][field])
                 for i in range(1, 37)]
        counts = (sum(d > 0 for d in delta), sum(d < 0 for d in delta), delta.count(0))
        check(counts, expected, model + " prompt comparisons")
        print(model, "more at max, more at xhigh, equal", counts)
    for model, expected in [
        ("gpt63", [(1, 10545), (180, 10546), (319, 10548)]),
        ("gpt62", [(57, 10536), (361, 10547), (473, 10547)]),
    ]:
        counts = [int(r[model + "_count"]) for r in hist]
        steps = [int(r[model + "_steps"]) for r in hist]
        totals = []
        for effort in EFFORTS:
            group = [r for r in rows if r["effort"] == effort]
            used = [min(int(r["requested"]), int(r[model + "_returned"])) for r in group]
            close = [int(r[model + "_gap_0_20"]) for r in group]
            totals.append((sum(close), sum(used) - len(used)))
            print(model, effort, totals[-1], "replies with short steps", sum(x > 0 for x in close))
        check(totals, expected, model + " short steps and denominators")
        check(sum(steps), sum(pairs for _, pairs in totals), "Total steps")
        check(sum(counts), sum(steps) + len(rows), "Numbers after cap")
        check(sum(steps[:21]), sum(n for n, _ in totals), "Steps of 0 to 20")
        check(sum(steps[21:51]), sum(int(r[model + "_gap_21_50"]) for r in rows),
              "Steps of 21 to 50")
        print(model, "numbers", sum(counts), "multiples of ten", sum(counts[9::10]),
              "steps of 21 to 50", sum(steps[21:51]))
        print("Uniform expectation for steps of 0 to 20",
              round(sum(steps) * (355 + 2 * sum(range(335, 355))) / 355**2))


def replay():
    ranks = read("ranks.csv")
    mixes = read("replay.csv")
    groups = ("1", "2")
    check(sorted((r["model"], r["group"], r["replies"]) for r in ranks),
          sorted(product(MODELS, groups, ("1", "2", "3"))), "Ranking stages")
    originals = {(r["model"], r["group"]): r for r in ranks if r["replies"] == "3"}
    wins = [0] * 4
    for group in groups:
        rows = [r for r in mixes if r["group"] == group]
        choices = [tuple(r["reply_" + str(i)] for i in range(1, 4)) for r in rows]
        check(sorted(choices), sorted(product(MODELS, repeat=3)), "Reply combinations")
        for row, ids in zip(rows, choices):
            winner = row["first_choice"]
            check(winner in MODELS, True, "Winner")
            for model, field in zip(MODELS, ("gpt63_rank", "gpt62_rank")):
                check(int(row[field]) == 1, winner == model, "First choice")
                if len(set(ids)) == 1:
                    check(row[field], originals[ids[0], group][field], "Original rank")
            wins[ids.count(MODELS[0])] += int(winner == MODELS[0])
    check(len(mixes), 16, "Replay size")
    check(wins, [0, 0, 6, 2], "GPT-6.3 wins by reply count")
    print("Four original rankings and twelve mixed combinations verified.")


if __name__ == "__main__":
    references()
    replay()
