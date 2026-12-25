"""Check the published MiniMax M4 study using only the Python standard library."""
import csv
import json
from pathlib import Path

folder = Path(__file__).parent


def read_rows(name):
    with (folder / name).open(encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


data = json.loads((folder / "fingerprints.json").read_text(encoding="utf-8"))
models = ["minimax-m4", "minimax-m3.1-flash"]
reference = read_rows("replies.csv")
tests = read_rows("holdout.csv")
benchmark = read_rows("../benchmark-2026-12-22-89-models.csv")
assert len(reference) == 72 and len(tests) == 12
assert len(benchmark) == 180
for i, model in enumerate(models):
    stats = data[("primary", "secondary")[i]]
    rows = [row for row in reference if row["model"] == model]
    assert stats["id"] == model and len(rows) == 36
    assert {int(row["prompt"]) for row in rows} == set(range(1, 37))
    assert sum(int(r["count_352"]) > 0 for r in rows) == (36, 11)[i]
    assert sum(int(r["count_352"]) for r in rows) == stats["frequency"][351]
    assert sum([r["first"], r["second"], r["third"]] == ["17", "304", "88"]
               for r in rows) == (10, 0)[i]
    assert sum(r["requested"] == r["returned"] for r in rows) == (28, 15)[i]
    assert sum(int(r["kept"]) for r in rows) == sum(stats["frequency"]) == (10580, 10513)[i]
    assert sum(int(r["repeats"]) for r in rows) == (719, 2270)[i]
    results = [r for r in benchmark if r["expected_model"] == model]
    assert len(results) == 2 and all(r["rank_3"] == "1" for r in results)

for filename, key in [("replay.csv", "replay"), ("without-first.csv", "withoutFirst")]:
    seen = set()
    for row in read_rows(filename):
        group = int(row["group"]) - 1
        mask = sum(models.index(row[f"reply_{i+1}"]) << i for i in range(3))
        assert (group, mask) not in seen
        seen.add((group, mask))
        entry = data[key][group][mask]
        assert entry["ranks"] == [int(row[k + "_rank"]) for k in ("m4", "flash")]
        assert entry["confidence"] == [float(row[k + "_confidence_pct"]) for k in ("m4", "flash")]
        if "otherWinner" in entry:
            assert (group, mask) == (0, 6) and row["first_choice"] == "mistral-5-nano"
            assert entry["otherWinner"]["confidence"] == float(row["first_choice_confidence_pct"])
        else:
            assert row["first_choice"] == models[entry["ranks"].index(1)]
    assert len(seen) == 16
print("Verified MiniMax M4 and M3.1 Flash reference counts, test rankings and 32 replay states.")
