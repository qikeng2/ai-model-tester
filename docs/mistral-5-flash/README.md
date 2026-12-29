# Mistral 5 Flash and Mistral 5 Nano

Flash began two different lists with 173, 42, 306 and 88. On prompt 10 all 294 picks were distinct. On prompt 33 it repeated 75 picks by position 294 and 93 by the end of the list. Nano made 45 repeats on prompt 10 and 11 on prompt 33.

## Measurements by prompt

[replies.csv](replies.csv) contains one row per model and reference prompt. Both models received the same 36 prompts and system instructions in the same order on December 22, 2026. The OpenRouter route was `openrouter/mistral/zdr`. The returned model IDs were `mistralai/mistral-5-flash` and `mistralai/mistral-5-nano`. The attempt number identifies the selected response for each prompt.

| Measurement | Flash | Nano |
| --- | ---: | ---: |
| Numbers requested | 10,584 | 10,584 |
| Numbers returned | 10,573 | 10,585 |
| Numbers scored | 10,544 | 10,584 |
| Lists with exact length | 31 | 35 |
| Lists opening with 173, 42 | 12 | 4 |
| Lists with no repeats | 7 | 2 |
| Repeat picks | 916 | 1,154 |
| Repeat picks in final 50 positions | 422 | 514 |

The parser counts valid integers from 1 through 355. Compare `returned` with `requested` for length accuracy. For each list we kept the first `min(requested, returned)` numbers. The frequency, position and gap columns use those picks. Positions start at 1. Each occurrence after the first in the same list adds one repeat. For the last 50 positions, earlier appearances anywhere in that list count. Empty repeat fields mean every pick was unique.

[fingerprints.json](fingerprints.json) contains the chart data for Flash (`primary`) and Nano (`secondary`). Index `n - 1` in `frequency` or `openings` counts the number n in all positions or in position one. Index d in `steps` counts adjacent pairs with absolute difference d. Under independent uniform sampling the chance of a gap up to 20 is `(355 + 2 * sum(355 - d for d in range(1, 21))) / 355**2`. Multiplying by 10,508 pairs gives 1,178.58 expected pairs for Flash. We observed 26.

For prompt p, `repeats[p - 1].traces` holds Flash and Nano in that order. Each trace gives repeat positions and, when a repeat occurs, the first repeated value and its original position. Use the trace length if present, otherwise the pair length. Count positions up to a cutoff to reproduce the slider.

## Independent tests

The [December 27 benchmark](../benchmark-2026-12-27-90-models.csv) ranks 90 candidates. Each model has two groups of three fresh prompts collected on December 22. [attempts.csv](attempts.csv) includes all 22 recorded attempts across the two models, with completion status and the collection cap flag. Flash needed seven attempts. Its first accepted list reached the 322-number cap and its first attempt on the second prompt stopped after 44 numbers. Nano needed fifteen attempts including seven failed and two invalid attempts.

[holdout.csv](holdout.csv) gives the twelve accepted lists used for scoring. Match them to attempts by model, group, reply and attempt. [progress.csv](progress.csv) gives each model's rank and the top three choices as accepted replies are added in order. In group 1 Flash moved from third behind Kimi K3.1 Pro and Amazon Ergo 1.0 to first on the second reply. Both models placed first in both groups with all three accepted replies.

## Replay

[replay.csv](replay.csv) records all eight choices per group, preserving the prompt and reply position. [without-first.csv](without-first.csv) uses the same combinations with one opening pick removed from each list and the requested lengths unchanged. Both runs used the shared detector from revision `10d6bf29`. Confidence is reported as a percentage rounded to one decimal place. In the JSON replay arrays, group and combination indices start at zero. Choosing Nano in positions one, two and three adds 1, 2 and 4 to the combination index, respectively. These 32 rankings reuse the same twelve accepted replies.

Only group 2 with Flash, Nano, Flash changed winners. Removing 207, 217 and 287 left 913 picks. Nano went from first at 51.4% to second at 42.3%. Flash rose from 48.0% to 56.5%.

## Check the measurements

Run this Python 3 snippet in this directory. It recalculates the comparisons from the published measurements and checks the rankings against the benchmark. The original model replies remain local.

```python
import csv
import json
from pathlib import Path

def rows(name):
    with open(name + ".csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))

data = json.loads(Path("fingerprints.json").read_text(encoding="utf-8"))
flash, nano = [data[key]["id"] for key in ("primary", "secondary")]
for i, model in enumerate((flash, nano)):
    ref = {int(r["prompt"]): r for r in rows("replies") if r["model"] == model}
    assert len(ref) == 36
    for p, row in ref.items():
        pair = data["repeats"][p - 1]
        trace = pair["traces"][i]
        n = min(int(row["requested"]), int(row["returned"]))
        assert n == int(row["kept"]) == trace.get("length", pair["length"])
        assert len(trace["positions"]) == int(row["repeats"])
        assert sum(x > n - 50 for x in trace["positions"]) == int(row["repeats_last_50"])
    assert sum(int(r["repeats"]) for r in ref.values()) == (916, 1154)[i]
    assert sum(r["first"] == "173" and r["second"] == "42"
               for r in ref.values()) == (12, 4)[i]
    if model == flash:
        for p in (10, 33):
            assert [int(ref[p][k]) for k in ("first", "second", "third", "fourth")] == [173, 42, 306, 88]
        assert [sum(x <= 294 for x in data["repeats"][p-1]["traces"][0]["positions"])
                for p in (10, 33)] == [0, 75]

benchmark = {r["group"]: r for r in rows("../benchmark-2026-12-27-90-models")}
for r in rows("progress"):
    b = benchmark[r["model"] + ":group-" + r["group"]]
    assert r["rank"] == b["rank_" + r["replies_used"]]

def winners(name):
    return {(r["group"], r["reply_1"], r["reply_2"], r["reply_3"]): r["first_choice"]
            for r in rows(name)}

a, b = winners("replay"), winners("without-first")
assert len(a) == 16 and a.keys() == b.keys()
assert [(k, a[k], b[k]) for k in a if a[k] != b[k]] == [(("2", flash, nano, flash), nano, flash)]
print("Verified both models and all 16 replay pairs")
```
