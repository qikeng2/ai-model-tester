"""Verify the Gemini 4 Hydrogen measurements and paired ranking tables."""
import csv
from itertools import product
from pathlib import Path


def read(name):
    with Path(__file__).with_name(name + ".csv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


H, C = "gemini-4-hydrogen", "gemini-4-carbon"
replies = read("replies")
bins = read("distributions")
probes = read("probes")
assert (len(replies), len(bins), len(probes)) == (288, 712, 12)
targets = {}
for model in H, C:
    rows = [r for r in replies if r["model"] == model]
    hist = {int(r["value"]): r for r in bins if r["model"] == model}
    assert set(hist) == set(range(356))
    assert len(rows) == 144
    assert {(int(r["run"]), int(r["query"])) for r in rows} == set(
        product(range(1, 5), range(1, 37))
    )
    for row in rows:
        request = int(row["requested"])
        assert targets.setdefault(row["query"], request) == request
        assert int(row["kept"]) == min(request, int(row["parsed"]))
    assert sum(int(r["kept"]) for r in rows) == 42336
    assert sum(int(r["picks"]) for r in hist.values()) == 42336
    assert sum(int(r["gaps_of_this_size"]) for r in hist.values()) == 42192
    for n, entry in hist.items():
        assert int(entry["openings"]) == sum(int(r["opening"]) == n for r in rows)
    for n in (42, 142, 184):
        assert int(hist[n]["picks"]) == sum(int(r[f"count_{n}"]) for r in rows)
    for n in (127, 137):
        assert int(hist[n]["gaps_of_this_size"]) == sum(int(r[f"gap_{n}"]) for r in rows)
    assert sum(int(hist[n]["gaps_of_this_size"]) for n in range(21)) == sum(
        int(r["small_steps"]) for r in rows
    )
    assert (int(hist[42]["openings"]), int(hist[42]["picks"])) == (
        (30, 141) if model == H else (0, 139)
    )
    assert sum(r["requested"] == r["parsed"] for r in rows) == (143 if model == H else 144)

for group, sizes in (("1", [322, 303, 312]), ("2", [294, 325, 297])):
    for model in H, C:
        selected = sorted(
            (r for r in probes if r["model"] == model and r["group"] == group),
            key=lambda r: r["slot"],
        )
        assert [int(r["slot"]) for r in selected] == [1, 2, 3]
        assert [int(r["kept"]) for r in selected] == sizes
        assert all(r["kept"] == r["requested"] for r in selected)
        assert all(int(r["attempt"]) == (1 if model == H else 2) for r in selected)


def rankings(name):
    rows = read(name)
    results = {}
    for row in rows:
        key = tuple(row[k] for k in ("group", "reply_1", "reply_2", "reply_3"))
        top = [row[k + "_choice"] for k in ("first", "second", "third")]
        assert len(set(top)) == 3
        for model, field in ((H, "hydrogen"), (C, "carbon")):
            rank = int(row[field + "_rank"])
            assert 1 <= rank <= 90
            if rank <= 3:
                assert top[rank - 1] == model
            else:
                assert model not in top
        results[key] = top[0]
    assert len(rows) == 16
    assert set(results) == set(product("12", (H, C), (H, C), (H, C)))
    return results


before = rankings("replay")
after = rankings("without-first")
assert [k for k in before if before[k] != after[k]] == [("1", H, H, C)]
assert before["1", H, H, C] == "gemini-helium" and after["1", H, H, C] == C
for group in "12":
    winners = [before[(group,) + mix] for mix in ((C, H, H), (H, C, H), (H, H, C))]
    assert winners == (["gemini-4-neon", H, "gemini-helium"] if group == "1" else [H] * 3)
print("Verified 288 reference replies, 12 held-out replies and 16 paired replays.")
