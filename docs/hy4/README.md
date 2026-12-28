# Hunyuan HY4 and HY4 Flash fingerprint study

HY4 and Flash both included 42 in the scored part of 35 out of 36 replies. They both omitted it on prompt 7. HY4 placed it second 19 times, while Flash did so twice, on prompts 2 and 10.

## Measurements by prompt

[replies.csv](replies.csv) pairs two reference samples from November 19, 2026. Both runs used OpenRouter, Tencent and reasoning effort `none`. The returned IDs were `tencent/hy4` on the FP4 route and `tencent/hy4-flash` on the FP8 route. Each pair has the same system prompt, user prompt and requested length.

| Measurement | HY4 | HY4 Flash |
| --- | ---: | ---: |
| Reference lists | 36 | 36 |
| Returned picks | 11,469 | 15,312 |
| Scored picks | 10,376 | 10,498 |
| Second pick was 42 | 19 | 2 |
| Occurrences of 42 | 35 | 39 |
| Repeats on the 22 equal-length pairs | 91 | 489 |

- `prompt` identifies the pair. `attempt` is the attempt that produced the accepted reply.
- `kept` is the smaller of `requested` and `returned`. All measurements below use the first `kept` values only.
- `first`, `second` and `third` record the opening three numbers. Each `count_N` column counts all picks of N.
- `repeats` counts picks already seen earlier in the same list. `first_repeat_at` uses one-based positions. A blank means there were no repeats. `repeats_last_50` checks the last 50 picks against all prior positions in that list.
- Steps are absolute differences between adjacent picks. Gap intervals include both endpoints. `ends_in_zero` counts multiples of ten.

In [fingerprints.json](fingerprints.json), HY4 is primary and Flash is secondary. The frequency and opening arrays start at 1. The step array starts at 0.

## Independent tests and replay

The [December 22 benchmark](../benchmark-2026-12-22-89-models.csv) includes two three-reply tests per model against 89 candidates. HY4 ranked first in both of its own tests. Flash ranked first in both Flash tests. [holdout.csv](holdout.csv) records the 12 accepted replies. For HY4 in Set 2, Reply 1 contained 292 of the 294 requested picks and Reply 3 took two attempts.

Each of two sets contains three ordered prompts. [replay.csv](replay.csv) records eight ways to assign each set to the two models, including the original single-model runs. The same 12 replies supply all 16 rows. [without-first.csv](without-first.csv) repeats the ranking after dropping position one from each scored list. Confidence is in percent, rounded to one decimal. For each zero-based JSON group index, add 1, 2 and 4 respectively for positions answered by Flash to get the index of a replay.

## Check the results

Run this Python snippet from the study directory to recalculate the position counts and equal-length comparison, then compare the two ranking tables.

```python
import csv
import json
from pathlib import Path

def rows(name):
    return list(csv.DictReader(Path(name).read_text().splitlines()))

data = json.loads(Path("fingerprints.json").read_text())
models = ["hy4", "hy4-flash"]
refs = rows("replies.csv")
assert len(refs) == 72
a, b = [{r["prompt"]: r for r in refs if r["model"] == m} for m in models]
assert a.keys() == b.keys() and len(a) == 36
assert all(a[k]["requested"] == b[k]["requested"] for k in a)
for group, name, seconds in [(a, "primary", 19), (b, "secondary", 2)]:
    assert [k for k, r in group.items() if r["count_42"] == "0"] == ["7"]
    assert sum(r["second"] == "42" for r in group.values()) == seconds
    assert sum(int(r["count_42"]) for r in group.values()) == data[name]["frequency"][41]

equal = [k for k in a if a[k]["kept"] == b[k]["kept"]]
assert len(equal) == 22 and sum(int(a[k]["kept"]) for k in equal) == 6313
assert [sum(int(g[k]["repeats"]) for k in equal) for g in (a, b)] == [91, 489]
assert sum(int(a[k]["repeats"]) < int(b[k]["repeats"]) for k in equal) == 21

def scores(name):
    return {(r["group"], r["reply_1"], r["reply_2"], r["reply_3"]): r
            for r in rows(name)}

full, trimmed = scores("replay.csv"), scores("without-first.csv")
assert full.keys() == trimmed.keys() and len(full) == 16
assert all(full[k]["first_choice"] == trimmed[k]["first_choice"] for k in full)
mix = ("2", "hy4-flash", "hy4", "hy4-flash")
assert [s[mix]["hy4_confidence_pct"] for s in (full, trimmed)] == ["64.6", "58.6"]
```
