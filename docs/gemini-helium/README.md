# Gemini Helium and Gemini 4 Neon

In four runs of the same 36 prompts, Gemini Helium included 355 in 51 of 144 lists. Gemini 4 Neon included it in 98. The prompts asked for 218 to 333 integers from 1 through 355. The difference at 355 was the largest absolute difference across the 355 frequency counts.

[89-candidate benchmark](../benchmark-2026-12-22-89-models.csv) · [Evaluation method](../evaluation.md) · [Top three per test](../evidence-89/predictions.csv)

## Measurements by prompt

Pair rows of [replies.csv](replies.csv) by run and prompt. Both models received the same system instructions, task and target length in each pair. Helium ran on December 18, 2026 and Neon on November 19, 2026 (UTC). All requests went through OpenRouter. Helium used Google AI Studio for all four runs.

| Run | Neon route | Helium lists with 355 | Neon lists with 355 |
| --- | --- | ---: | ---: |
| 1 | Vertex AI global | 13 | 21 |
| 2 | Google AI Studio | 16 | 30 |
| 3 | Vertex AI global | 11 | 24 |
| 4 | Vertex AI US | 11 | 23 |

In the second run, both models included 355 on 13 prompts. Only Neon included it on 17 and only Helium on three. Both omitted it on three. Across all four runs, summing by prompt gives 24 prompts where Neon led, seven ties and five where Helium led (4, 6, 12, 16 and 21).

- `returned` counts parsed integers. All other measurements use the first `kept` integers, up to the requested length. `first` is the opening value. Positions start at one, with blanks for absent events.
- `count_319`, `count_354` and `count_355` count occurrences. A repeated pick is any occurrence after the first in that list. The last 50 positions use the entire earlier history of the list.
- `gap_0_20` and `gap_127` count absolute differences between neighboring picks within each list. For independent uniform draws, the probability of a gap at most 20 is (355 + 2 × sum(335 through 354)) / 355². Across Helium's 42,188 pairs that gives an expected 4,732, rounded to the nearest pair. Four were observed.
- [fingerprints.json](fingerprints.json) contains Helium as `primary` and Neon as `secondary`. Frequency and opening counts start at number 1. Step counts start at gap 0.

## Independent tests and replay

[holdout.csv](holdout.csv) contains measurements for six separate test replies per model. Pair them by group and reply number. All twelve passed on the first attempt. Each model ranked first in both of its three-reply tests with the other model second.

[replay.csv](replay.csv) scores all eight source combinations per group with the 89-candidate detector. Each reply stays in its original prompt slot. [without-first.csv](without-first.csv) repeats the scoring after removing the first integer of each capped list. Confidence is a percentage rounded to one decimal place. In the JSON replay arrays the outer index is group minus one. Choose Neon in slots 1, 2 and 3 by adding 1, 2 and 4 respectively to the inner index, starting from zero.

To recount the data, run this Python snippet from this directory.

```python
import csv
from pathlib import Path

def read(name):
    with Path(name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

rows = read("replies.csv")
for model in ("gemini-helium", "gemini-4-neon"):
    group = [r for r in rows if r["model"] == model]
    assert len(group) == 144
    assert all(int(r["count_355"]) <= 1 for r in group)
    for field in ("kept", "count_355", "gap_0_20", "repeats"):
        print(model, field, sum(int(r[field]) for r in group))

def winners(name):
    return {tuple(r[k] for k in ("group", "reply_1", "reply_2", "reply_3")):
            r["first_choice"] for r in read(name)}

full, trimmed = winners("replay.csv"), winners("without-first.csv")
assert full.keys() == trimmed.keys() and len(full) == 16
print([k for k in full if full[k] != trimmed[k]])
```

Helium totals are 42,332 picks, 51 occurrences of 355, four small gaps and 719 repeats. Neon totals are 42,336, 98, 14 and 1,116. Only group 1 with Helium, Helium and Neon changed winner. Helium led at 48.6% with the openings. Neon led at 58.9% after their removal.
