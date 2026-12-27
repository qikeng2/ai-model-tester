# Qwen4 Max and Qwen4 35B-A3B

Across 36 lists, Max repeated an earlier number 3 times in the first 50 positions and 463 times in the last 50. Looking only at the last 50 numbers of each list and forgetting its earlier picks gives just one duplicate.

[89-candidate benchmark](../benchmark-2026-12-22-89-models.csv) · [Evaluation method](../evaluation.md) · [Top three per test](../evidence-89/predictions.csv)

## Measurements by prompt

[replies.csv](replies.csv) pairs replies by prompt. Alibaba served both models through OpenRouter with minimal reasoning effort. Max ran on November 29 and 35B-A3B on December 5, 2026 (UTC). Each pair shared the instructions, task and target. All Max replies came from attempt 1. The retained 35B-A3B replies for prompts 6, 12 and 23 came from attempt 2.

The scoring inputs match Dubias revision `fec1f13a4a747eddbe6b787dd07d4d70a6eb5c08`. Count the parsed integers in `returned`. Retain up to the requested number, starting from the first pick. All subsequent columns describe these retained picks.

- The three opening picks and the counts of 15, 205 and 217 describe each list. Gaps are absolute differences between consecutive picks within a reply, inclusive of both endpoints. The last column counts multiples of ten.
- Compare each pick with all earlier picks in that list. Record its position if the same number has appeared before. Positions start at 1. Leave the first repeat position blank for a list of distinct numbers.
- Count repeated positions up to 50 and those strictly above `kept - 50` separately. For `duplicates_within_last_50`, reset the history at the start of the final 50 positions and subtract the distinct count in that window from 50.
- [fingerprints.json](fingerprints.json) contains Max as primary and 35B-A3B as secondary. Frequency and opening indices start at number 1. Step indices start at 0. For each prompt the first repeat trace is Max. Use the trace's own length when present, otherwise the pair length. The shorter 35B-A3B replies end at 305 and 303 on prompts 29 and 32.

## Independent tests and replay

[holdout.csv](holdout.csv) contains two independent three-prompt groups per model. All twelve replies were accepted on attempt 1. Score each of the eight source choices per group in prompt order. The four single-model rows in [replay.csv](replay.csv) reproduce the independent tests. The other twelve combine their replies.

[without-first.csv](without-first.csv) drops the first number from each retained list and scores it with the same target. Percentages are rounded to one decimal. In the JSON replay arrays use group minus one for the outer index. Add 1, 2 and 4 for a 35B-A3B answer in the first, second and third slots respectively, starting from zero.

Run this Python 3 check in the study directory.

```python
import csv
import json
from pathlib import Path

def read(file):
    with Path(file).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

data = json.loads(Path("fingerprints.json").read_text(encoding="utf-8"))
for i, key in enumerate(("primary", "secondary")):
    rows = [r for r in read("replies.csv") if r["model"] == data[key]["id"]]
    assert len(rows) == 36
    for r in rows:
        pair = data["repeats"][int(r["prompt"]) - 1]
        trace = pair["traces"][i]
        n = trace.get("length", pair["length"])
        positions = trace["positions"]
        assert n == int(r["kept"]) and len(positions) == int(r["repeats"])
        assert sum(p <= 50 for p in positions) == int(r["repeats_first_50"])
        assert sum(p > n - 50 for p in positions) == int(r["repeats_last_50"])
    for field in ("kept", "repeats", "repeats_first_50", "repeats_last_50",
                  "duplicates_within_last_50"):
        print(key, field, sum(int(r[field]) for r in rows))

for filename in ("replay.csv", "without-first.csv"):
    rows = read(filename)
    assert len(rows) == 16
    for row in rows:
        sources = [row["reply_" + str(i)] for i in (1, 2, 3)]
        assert sources.count(row["first_choice"]) >= 2
```

Max totals are 10,584 picks, 1,163 repeats, 3 early, 463 late and 1 duplicate within the final window. The corresponding 35B-A3B totals are 10,571, 1,987, 9, 753 and 9. In group 1 with Max answering only the third prompt, removing the opening picks narrowed the gap between the two models from 47.2 to 22.6 percentage points.
