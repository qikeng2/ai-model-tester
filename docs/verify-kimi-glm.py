"""Compare the Kimi and GLM article measurements with their charts and benchmark."""
import csv
import json
from pathlib import Path

root = Path(__file__).parent


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


benchmark = read_csv(root / "benchmark-2026-12-22-89-models.csv")
for slug, columns in [("kimi-k3-2-flash", ("flash", "pro")), ("glm-5-4", ("glm54", "fable52"))]:
    folder = root / slug
    data = json.loads((folder / "fingerprints.json").read_text(encoding="utf-8"))
    models = [data["primary"]["id"], data["secondary"]["id"]]
    replies = read_csv(folder / "replies.csv")
    ranks = read_csv(folder / "ranks.csv")
    distribution = read_csv(folder / "distributions.csv")
    assert len(distribution) == 355 and len(ranks) == 12
    for i, key in enumerate(("primary", "secondary")):
        stats = data[key]
        rows = [r for r in replies if r["model"] == stats["id"]]
        assert len(rows) == stats["replies"]
        assert sum(r["returned"] == r["requested"] for r in rows) == stats["exact"]
        assert sum(int(r["kept"]) for r in rows) == sum(stats["frequency"])
        names = ("flash_low", "flash_max") if columns[i] == "flash" else (columns[i],)
        for metric, suffix in [("frequency", ""), ("steps", "_steps")]:
            assert [sum(int(r[n + suffix]) for n in names) for r in distribution] == stats[metric]
        if "openings" in stats:
            assert [int(r[columns[i] + "_opening"]) for r in distribution] == stats["openings"]
        for r in ranks:
            if r["model"] == stats["id"]:
                match = next(b for b in benchmark if b["group"] == r["model"] + ":group-" + r["group"])
                assert r[columns[i] + "_rank"] == match["rank_" + r["replies"]]

    if slug == "kimi-k3-2-flash":
        for effort, exact, repeats in [("low", 1, 1443), ("max", 34, 161)]:
            batch = [r for r in replies if r["effort"] == effort]
            assert len(batch) == 36
            assert sum(r["returned"] == r["requested"] for r in batch) == exact
            assert sum(int(r["common_repeats"]) for r in batch) == repeats
        assert data["replay"][1][3]["confidence"] == [97.2, 2.7]
    else:
        for model, count, repeats in zip(models, (19, 7), (244, 17)):
            batch = [r for r in replies if r["model"] == model]
            assert sum((r["first"], r["second"], r["third"]) == ("217", "43", "308")
                       for r in batch) == count
            assert sum(int(r["repeats"]) for r in batch) == repeats
        assert data["replay"][1][5]["confidence"] == [49, 50.1]
        assert data["withoutFirst"][1][5]["confidence"] == [55.4, 44.2]

    for field, file in [("replay", "replay.csv"), ("withoutFirst", "without-first.csv")]:
        if field not in data:
            continue
        seen = set()
        for row in read_csv(folder / file):
            group = int(row["group"]) - 1
            mask = sum(models.index(row[f"reply_{j+1}"]) << j for j in range(3))
            assert (group, mask) not in seen
            seen.add((group, mask))
            state = data[field][group][mask]
            assert state["ranks"] == [int(row[c + "_rank"]) for c in columns]
            assert state["confidence"] == [float(row[c + "_confidence_pct"]) for c in columns]
            assert row["first_choice"] == models[state["ranks"].index(1)]
        assert len(seen) == 16
    print(slug, "verified")
