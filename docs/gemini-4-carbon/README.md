# Gemini 4 Carbon and Gemini 4 Argon

Carbon met the requested length in 144 of 144 reference replies and Argon in 107. Both models chose 88 more often than any other number. In one replay, removing the first number of each list changed the first match from Carbon to Argon.

## Measurements by prompt

[replies.csv](replies.csv) pairs 36 prompts across four runs per model. Both models received matching instructions, prompts and target lengths. Run 1 used Vertex AI US on November 10 for Carbon and November 11 for Argon. Runs 2, 3 and 4 used Google AI Studio, Vertex AI global and Vertex AI US on November 19, 2026, respectively. OpenRouter reported the IDs `google/gemini-4-carbon` and `google/gemini-4-argon`.

| Measurement | Carbon | Argon |
| --- | ---: | ---: |
| Numbers scored | 42,336 | 42,296 |
| Lists with exact length | 144 | 107 |
| Lists without a repeat | 54 | 58 |
| Repeat picks | 712 | 601 |
| Repeats in the last 50 positions | 608 | 492 |
| Occurrences of 88 | 169 | 170 |
| Picks from 1 through 5 | 394 | 236 |
| Neighboring pairs at most 20 apart | 21 | 22 |
| Neighboring pairs exactly 135 apart | 363 | 358 |

- `returned` counts valid numbers recorded before scoring. Three Argon reference lists hit the limit of 500 valid picks and have `completion=truncated`. The scorer uses the first `kept` picks, up to the requested count. For exact lengths require a complete reply and matching counts.
- `first` and `second` are the two opening numbers. Each `count_N` includes every occurrence of N in the scored portion. `distinct_1_5` counts how many of the five smallest values appeared at least once.
- A repeat is any pick seen earlier in the same list. `first_repeat_at` starts at one and is blank for an entirely distinct list. The last 50 positions use the whole list history.
- Gaps count absolute differences within each list. For two independent, uniform picks from 1 to 355, the probability of a gap up to 20 is (355 + 2 × (354 + … + 335)) / 355². Multiplying by 42,192 gives 4,732.27 expected pairs for Carbon.
- [fingerprints.json](fingerprints.json) contains the aggregate histograms, color grids and replay results. Carbon is primary. Frequency and opening arrays begin at number 1, while step arrays begin at gap 0.

## Ranking inputs

The [December 27 benchmark](../benchmark-2026-12-27-90-models.csv) ranks 90 candidates using [Dubias revision 10d6bf29](https://github.com/Ikaleio/lm-detector/commit/10d6bf291a03424066f7e6fa6854f51d58600371). The source manifest selects attempt 2 for all 12 replies across the two models. Each model answered the same six test prompts twice. The benchmark groups these by prompt set, with three slots per set.

[holdout.csv](holdout.csv) includes both attempts. Here `route` gives the provider label reported on each test record. The first attempts used Google AI Studio, and the selected responses reported Google. All 24 records ended normally and have `capped=0`. The collection limit was the requested length. Compare [first-pass.csv](first-pass.csv) with the benchmark’s `first_pass_rank`. On the original Argon Set 2, Carbon came first at 51.7% and Argon second at 46.2%. On the selected Argon replies, Argon came first at 92.7%.

[replay.csv](replay.csv) and [without-first.csv](without-first.csv) reuse the 12 selected replies. For each set, assign Carbon or Argon to each of the same three slots. For the second file remove the opening pick of each scored list and keep the original target lengths. Rank the three lists together against all 90 models. Confidence is a percentage rounded to one decimal place. In the JSON, the first set has index 0. Add 1, 2 and 4 for Argon in slots 1, 2 and 3 respectively to find the index within a set.

## Recalculate from the tables

Run this Python code in the study directory. It checks the matched lengths, compares the small numbers by prompt and locates the one replay whose winner changed.

```python
import csv
from pathlib import Path

def rows(name):
    return list(csv.DictReader(Path(name + ".csv").read_text(encoding="utf-8").splitlines()))

def small(row):
    return sum(int(row[f"count_{i}"]) for i in range(1, 6))

def references(model):
    return {(r["run"], r["prompt"]): r for r in rows("replies")
            if r["model"] == "gemini-4-" + model}

c, a = references("carbon"), references("argon")
assert c.keys() == a.keys() and len(c) == 144
for model in (c, a):
    data = list(model.values())
    print(sum(r["completion"] == "complete" and r["requested"] == r["returned"] for r in data))
    print(sum(map(small, data)), sum(int(r["repeats"]) for r in data))

equal = [k for k in c if c[k]["kept"] == a[k]["kept"]]
assert len(equal) == 143
for model in (c, a):
    print(sum(int(model[k]["kept"]) for k in equal), sum(small(model[k]) for k in equal))

diff = [sum(small(c[k]) - small(a[k]) for k in c if k[1] == str(p)) for p in range(1, 37)]
assert sum(d > 0 for d in diff) == 30
assert [i for i, d in enumerate(diff, 1) if d < 0] == [5, 12, 19, 28, 33]

def replay(name):
    return {(r["group"], r["reply_1"], r["reply_2"], r["reply_3"]): r for r in rows(name)}

before, after = replay("replay"), replay("without-first")
assert before.keys() == after.keys() and len(before) == 16
changed = [k for k in before if before[k]["first_choice"] != after[k]["first_choice"]]
assert changed == [("1", "gemini-4-argon", "gemini-4-carbon", "gemini-4-argon")]
for table in (before, after):
    row = table[changed[0]]
    print(row["first_choice"], row["first_choice_confidence_pct"])
```
