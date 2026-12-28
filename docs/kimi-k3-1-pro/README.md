# Kimi K3.1 Pro fingerprint measurements

Kimi K3.1 Pro returned every number from 1 to 355 in 16 of 36 reference replies. The longest prompt requested 333 picks. Eight replies covered the entire range in their first 355 positions. None of the 72 Kimi K3.2 Flash replies covered the range.

## Measurements by prompt

[replies.csv](replies.csv) contains one row per accepted reference reply. Match rows by `prompt` to compare the same request and system prompt. Each of the 36 prompts has three rows.

| Model | Collection date | Channel | Effort | Exact lengths | Picks kept |
| --- | --- | --- | --- | ---: | ---: |
| Kimi K3.1 Pro | 2026-10-24 | OpenRouter, Moonshot AI MXFP4 | none | 0/36 | 10,507 |
| Kimi K3.2 Flash | 2026-12-22 | Kimi Code | low | 1/36 | 10,240 |
| Kimi K3.2 Flash | 2026-12-22 | Kimi Code | max | 34/36 | 10,583 |

- `returned` counts parsed picks. `distinct_returned` counts distinct values across the whole reply. `distinct_first_355` uses up to 355 picks.
- `kept` is the smaller of `requested` and `returned`. The remaining measurements use the first `kept` picks only.
- `first`, `second` and `third` are opening values. `count_10` and `count_287` count occurrences. `ends_in_zero` counts multiples of ten.
- `repeats` counts positions whose value already appeared in the same reply. `first_repeat_at` is one-based and blank for a list with no repeats. `repeats_last_50` checks the last 50 positions against all earlier positions in the reply.
- `gap_0_20` and `gap_21_50` count absolute differences between adjacent picks, with both bounds included. Each list contributes `kept - 1` steps.

In [fingerprints.json](fingerprints.json), Pro is primary and Flash combines both effort settings. The frequency and opening arrays start at number 1. The step array starts at distance 0. The two models have different reference sample counts.

## Independent tests and replays

The [89-model benchmark](../benchmark-2026-12-22-89-models.csv) includes two independent three-reply tests for each model. Both models ranked first in both of their own tests. [holdout.csv](holdout.csv) lists the twelve accepted replies by model, group and prompt position. The attempt column records the attempt that yielded the accepted reply. In group 1, Pro needed two attempts for reply 3. Flash needed two and five attempts for replies 1 and 2.

[replay.csv](replay.csv) records all eight assignments per group, including the two original tests in each group. Match the group and the three model columns to [without-first.csv](without-first.csv). In the second run we dropped the first value after applying each length limit, then ranked the three lists together against the same 89 candidates. Confidence values are percentages rounded to one decimal place. For the JSON replay arrays, use group minus one and add 1, 2 and 4 respectively for each position answered by Flash.

## Check the totals

Run this Python snippet from this directory to recalculate the coverage, scored lengths, frequency of 10 and mixed-reply counts from the published measurements and ranks.

```python
import csv
import json
from pathlib import Path

def rows(name):
    return list(csv.DictReader(Path(name).read_text().splitlines()))

data = json.loads(Path("fingerprints.json").read_text())
pro = data["primary"]["id"]
flash = data["secondary"]["id"]
lists = [r for r in rows("replies.csv") if r["model"] == pro]
assert len(lists) == 36
assert sum(r["distinct_returned"] == "355" for r in lists) == 16
assert sum(r["distinct_first_355"] == "355" for r in lists) == 8
assert sum(int(r["kept"]) for r in lists) == sum(data["primary"]["frequency"]) == 10507
assert sum(int(r["count_10"]) for r in lists) == data["primary"]["frequency"][9] == 56
assert sum(int(r["kept"]) - 1 for r in lists) == sum(data["primary"]["steps"]) == 10471

def winners(name):
    return {(r["group"], r["reply_1"], r["reply_2"], r["reply_3"]): r["first_choice"]
            for r in rows(name)}

original = winners("replay.csv")
assert len(original) == 16 and original == winners("without-first.csv")
two_pro = [winner for key, winner in original.items() if key[1:].count(pro) == 2]
assert len(two_pro) == 6 and two_pro.count(pro) == 5
assert original["1", pro, pro, flash] == pro
assert original["2", pro, pro, flash] == flash
```
