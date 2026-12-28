# Hunyuan HY4.1 Flash fingerprint study

On all 36 prompts HY4.1 Flash returned the requested count at High. With reasoning off it returned 34 long lists and two short ones. The 72 reference replies contribute to one model fingerprint.

## Measurements by prompt

[replies.csv](replies.csv) contains 108 accepted reference measurements. Match the rows by prompt. All three runs used identical prompts and system instructions through Tencent FP8 on OpenRouter.

| Run | Date | Exact lengths | Scored picks | Repeat picks |
| --- | --- | ---: | ---: | ---: |
| HY4.1 Flash, none | 2026-12-27 | 0/36 | 10,546 | 1,241 |
| HY4.1 Flash, high | 2026-12-27 | 36/36 | 10,584 | 1,731 |
| HY4 Flash, none | 2026-11-19 | 0/36 | 10,498 | 755 |

- `requested` is the target length and `returned` counts valid picks recorded up to a limit of 500 per reply. A row with `completion=truncated` reached that limit. The model may have continued. Only the first `kept` values enter the fingerprint. This is the smaller of the two lengths.
- `first`, `second` and `third` are the opening picks. Each `count_N` is the number of occurrences of N in the scored list.
- Each pick already seen in the same list adds one to `repeats`. The one-based `first_repeat_at` is empty when there is no repeat. `repeats_last_50` checks every pick in the final 50 against all earlier positions.
- Gap columns count absolute differences between neighbors, inclusive of both endpoints. `ends_in_zero` counts multiples of ten. Counts restart for each list.

In [fingerprints.json](fingerprints.json), HY4.1 Flash is primary and combines both effort settings. HY4 Flash is secondary. Frequency and opening arrays start at number 1. The step array starts at 0.

## Rankings

The [December 27 benchmark](../benchmark-2026-12-27-90-models.csv) uses 90 candidates from [Dubias revision 10d6bf29](https://github.com/Ikaleio/lm-detector/commit/10d6bf291a03424066f7e6fa6854f51d58600371). Across all models, 180 of 182 groups were complete. The recorded model ranked first in 169 complete groups and in the top three in 177.

### How to read the saved lengths

Both HY4.1 Flash groups used reasoning off on the same Tencent FP8 route as the reference run. They used six new prompts. The evaluation collector stopped at each requested count (294 to 325 valid numbers). All six HY4.1 Flash replies and all six HY4 Flash replies have `capped=1` and `completion=truncated`. In this file, `recorded` counts saved values and `max_numbers` gives the collection limit. The saved lengths cannot tell us how often the model would have stopped at the requested count.

For length accuracy, use the 36 reference prompts per setting in [replies.csv](replies.csv). With reasoning off, 29 lists reached the 500-number limit, five others exceeded the requested length and two fell short. All 36 High replies ended normally at the requested count.

[holdout.csv](holdout.csv) contains the measurements from six fresh replies per model. Each set compares three prompts in the same order. The replay uses the same twelve replies across all combinations.

[replay.csv](replay.csv) contains all eight assignments per set. Match the group and three model columns with [without-first.csv](without-first.csv) for the results after removing the first pick in each scored list. The JSON array index within each group adds 1, 2 and 4 respectively when the earlier HY4 Flash answered each prompt. Confidence is expressed as a percentage rounded to one decimal place.

## Recalculate the comparisons

Run this Python example in the study folder.

```python
import csv
from pathlib import Path

def rows(name):
    return list(csv.DictReader(Path(name).read_text().splitlines()))

refs = rows("replies.csv")
new, old = "hy4.1-flash", "hy4-flash"
off, high = [{r["prompt"]: r for r in refs if r["model"] == new and r["effort"] == setting}
             for setting in ("none", "high")]
assert off.keys() == high.keys() and len(high) == 36
assert all(r["completion"] == "complete" and r["returned"] == r["requested"] for r in high.values())
assert sum(r["completion"] == "truncated" and r["returned"] == "500" for r in off.values()) == 29
tests = rows("holdout.csv")
assert len(tests) == 12 and sum(r["model"] == new for r in tests) == 6
assert all(r["recorded"] == r["requested"] == r["max_numbers"] and
           r["capped"] == "1" and r["completion"] == "truncated" for r in tests)
assert all(r["returned"] != r["requested"] for r in off.values())
equal = [k for k in off if off[k]["kept"] == high[k]["kept"]]
assert len(equal) == 34 and sum(int(off[k]["kept"]) for k in equal) == 10032
assert [sum(int(g[k]["repeats"]) for k in equal) for g in (off, high)] == [1188, 1729]
assert sum(int(high[k]["repeats"]) > int(off[k]["repeats"]) for k in equal) == 22

def scores(name):
    return {(r["group"], r["reply_1"], r["reply_2"], r["reply_3"]): r
            for r in rows(name)}

full, trimmed = scores("replay.csv"), scores("without-first.csv")
assert full.keys() == trimmed.keys() and len(full) == 16
assert all(full[k]["first_choice"] == trimmed[k]["first_choice"] for k in full)
assert [s["2", old, old, new]["hy41_confidence_pct"] for s in (full, trimmed)] == ["60.0", "50.4"]
complete = [r for r in rows("../benchmark-2026-12-27-90-models.csv") if r["complete"] == "1"]
assert len(complete) == 180
assert sum(r["rank_3"] == "1" for r in complete) == 169
assert sum(r["rank_3"] in ("1", "2", "3") for r in complete) == 177
```
