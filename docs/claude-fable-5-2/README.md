# Claude Fable 5.2 and Claude Sonnet 5.6

Fable completed 27 of 36 lists without repeating a number. Sonnet completed three. In the four tests with three independent replies from a single model, the recorded model ranked first every time.

[89-candidate benchmark](../benchmark-2026-12-22-89-models.csv) · [Evaluation method](../evaluation.md) · [Top three per test](../evidence-89/predictions.csv)

## Measurements by prompt

[Reference measurements](replies.csv) pair the two models on 36 prompts. The system instructions, task text and target length matched within each pair. Anthropic served both models via OpenRouter on November 9, 2026 for Fable and December 22, 2026 for Sonnet (UTC). The data and scoring files match Dubias revision `fec1f13a4a747eddbe6b787dd07d4d70a6eb5c08`.

- `returned` counts parsed integers. Keep the first `requested` numbers, or all numbers for a short reply. The other measurements use this retained list. The first three columns after `kept` give the opening picks. The two count columns include every occurrence of 1 and 217.
- Count a repeat each time a pick occurred earlier in the same list. Positions start at one. A blank `first_repeat_at` marks a list of distinct numbers. For the last 50 positions, compare each pick with the entire prefix.
- Count absolute differences between adjacent picks within each list. Both gap ranges include their endpoints. `ends_in_zero` counts multiples of ten.
- In [fingerprints.json](fingerprints.json), primary is Fable and secondary is Sonnet. Frequency and opening arrays start at 1. The step array starts at 0. Fable's steps of 113 and 135 tied at 76 occurrences each.

## Independent tests and replay

[Holdout measurements](holdout.csv) cover two additional groups of three replies per model. All twelve replies passed on the first attempt. Each group has eight combinations of sources in [replay.csv](replay.csv). Keep each reply in its original prompt slot. The single-model combinations reproduce the four independent tests. The other twelve rows reuse those replies.

[Without the first pick](without-first.csv) scores each combination after dropping the first number from each retained list. Keep the original requested length. Confidence is a percentage rounded to one decimal place. In each JSON replay array use group minus one for the outer index. Starting at zero, add 1, 2 and 4 to the inner index for Sonnet in the first, second and third slots respectively.

Run this check in the study directory with Python 3.

```python
import csv
from pathlib import Path

def read(name):
    with Path(name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

fable, sonnet = "claude-fable-5.2", "claude-sonnet-5.6"
for model in (fable, sonnet):
    rows = [r for r in read("replies.csv") if r["model"] == model]
    assert len(rows) == len({r["prompt"] for r in rows}) == 36
    print(model, sum(r["repeats"] == "0" for r in rows),
          sum(int(r["repeats"]) for r in rows), sum(int(r["kept"]) for r in rows))

def scores(name):
    return {tuple(r[k] for k in ("group", "reply_1", "reply_2", "reply_3")):
            (r["first_choice"], r["first_choice_confidence_pct"]) for r in read(name)}

full, trimmed = scores("replay.csv"), scores("without-first.csv")
assert len(full) == 16 and full.keys() == trimmed.keys()
assert all(full[k][0] == trimmed[k][0] for k in full)
for group in ("1", "2"):
    key = (group, sonnet, sonnet, fable)
    print(group, full[key], trimmed[key])
```

Fable recorded 17 repeats in 10,537 picks and Sonnet recorded 129 in 10,439. With Sonnet answering twice and Fable last, Fable led in group 1 at 71.3% and 86.5% respectively. Sonnet led in group 2 at 98.5% and 95.0%.
