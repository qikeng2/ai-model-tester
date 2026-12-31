"""Run python verify.py next to the five GPT-6.2 Sol CSVs."""

import csv
from collections import Counter
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOL, ASTRA = "gpt-6.2-sol", "gpt-6.2-astra"


def rows(name):
    with (ROOT / (name + ".csv")).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def check(condition, message):
    if not condition:
        raise ValueError(message)


replies = rows("replies")
dist = rows("distributions")
for model, size in [(SOL, 144), (ASTRA, 108)]:
    data = [r for r in replies if r["model"] == model]
    bins = [r for r in dist if r["model"] == model]
    check(len(data) == size, "Reference reply count")
    check([int(b["value"]) for b in bins] == list(range(356)), "Histogram bins")
    check(all(int(r["kept"]) == min(int(r["requested"]), int(r["parsed"]))
              for r in data), "Length cap")
    openings = Counter(int(r["opening"]) for r in data)
    check(all(openings[int(b["value"])] == int(b["openings"]) for b in bins),
          "Opening frequencies")
    total = sum(int(r["kept"]) for r in data)
    gaps = [int(b["gaps_of_this_size"]) for b in bins]
    check(total == sum(int(b["picks"]) for b in bins), "Picks")
    check(total - size == sum(gaps), "Gaps")
    check(sum(gaps[:21]) == sum(int(r["small_steps"]) for r in data), "Short steps")
    check(gaps[0] == sum(int(r["adjacent_repeats"]) for r in data), "Repeats")
    print(model, size, "lists,", total, "picks,", openings[217], "start with 217")

low = [{r["query"] for r in replies if r["model"] == SOL and
        r["route"] == route and r["effort"] == "low" and r["opening"] == "217"}
       for route in ("direct", "openrouter")]
check([len(low[0]), len(low[1]), len(low[0] & low[1])] == [15, 15, 10], "Overlap")
probes = {(r["group"], r["slot"], r["model"]): r for r in rows("probes")}
check(len(probes) == 12, "Test replies")
for group, slot in product("12", "123"):
    pair = [probes[group, slot, m] for m in (SOL, ASTRA)]
    check(len({r[k] for r in pair for k in ("requested", "kept")}) == 1, "Paired lengths")


def replay(name):
    records = rows(name)
    table = {(r["group"], r["reply_1"], r["reply_2"], r["reply_3"]): r for r in records}
    check(len(records) == 16 and set(table) == set(product("12", *[(SOL, ASTRA)] * 3)),
          "Incomplete replay")
    for key, row in table.items():
        winner = Counter(key[1:]).most_common(1)[0][0]
        prefix = "sol" if winner == SOL else "astra"
        check(row["first_choice"] == winner and row[prefix + "_rank"] == "1",
              "Majority match")
        check(row[prefix + "_confidence_pct"] == row["first_choice_confidence_pct"],
              "Confidence mismatch")
    return table


original, removed = replay("replay"), replay("without-first")
for key in [("1", SOL, SOL, SOL), ("1", ASTRA, SOL, ASTRA)]:
    opening = [probes[key[0], str(i), m]["opening"] for i, m in enumerate(key[1:], 1)]
    check(opening == ["247", "217", "247"], "Unexpected first numbers")
    print(opening, original[key]["first_choice"], original[key]["first_choice_confidence_pct"])
check(all(original[k]["first_choice"] == removed[k]["first_choice"] for k in original),
      "Winner change")
print("16 replays checked. All winners survived removal of the first pick.")
