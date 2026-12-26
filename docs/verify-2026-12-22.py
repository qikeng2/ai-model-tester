"""Recount the two December 22 reports. Optionally check Tool Benchmarks inputs."""
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path
from statistics import mean

DOCS = Path(__file__).resolve().parent


def read(name):
    with (DOCS / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check(condition, message):
    if not condition:
        raise ValueError(message)


def indexed(rows, key, size):
    records = {row[key]: row for row in rows}
    check(len(records) == len(rows) == size and "" not in records, key + " IDs")
    return records


def check_overlap(models, groups):
    refs, tests = {}, {}
    for row in read("evidence-89/overlap.csv"):
        split, group = row["split"], row["group"]
        pos = int(row["position"])
        if split == "reference":
            check(not group and pos not in refs, "Reference position")
            dest, key = refs, pos
        else:
            check(split == "test" and (group, pos) not in tests, "Test position")
            dest, key = tests, (group, pos)
        pair = (row["prompt_sha256"], row["reply_sha256"])
        for value in pair:
            check(len(value) == 64 and all(c in "0123456789abcdef" for c in value), "Invalid digest")
        dest[key] = pair
    total = sum(int(r["training_replies"]) for r in models.values())
    check(set(refs) == set(range(1, total + 1)), "Reference coverage")
    check(set(tests) == {(g, n) for g in groups for n in (1, 2, 3)}, "Test coverage")
    print(f"Overlap check: {len(tests)} selected replies vs {total} reference replies")
    for i, label in enumerate(("Prompt", "Reply")):
        common = {x[i] for x in refs.values()} & {x[i] for x in tests.values()}
        check(not common, label + " overlap detected")
        print(label, "exact matches:", len(common))


def fingerprint():
    models = indexed(read("evidence-89/reference-counts.csv"), "model", 89)
    for model, r in models.items():
        check(int(r["panel_replies"]) == 36 and int(r["training_replies"]) ==
              36 + int(r["additional_queries"]) + int(r["additional_probes"]), model)
    check(sum(int(r["training_replies"]) for r in models.values()) == 4285, "Library size")
    check(len({r["family"] for r in models.values()}) == 17, "Families")
    rows = indexed(read("benchmark-2026-12-22-89-models.csv"), "group", 180)
    done = {g: r for g, r in rows.items() if r["complete"] == "1"}
    predictions = indexed(read("evidence-89/predictions.csv"), "group", 178)
    check(done.keys() == predictions.keys(), "Completed groups")
    check(len({r["expected_model"] for r in done.values()}) == 88, "Target coverage")
    family = 0
    bins = [0.0] * 10
    bands = Counter()
    ranks = {"rejected"} | {str(n) for n in range(1, len(models) + 1)}
    for g, r in rows.items():
        target = r["expected_model"]
        check(target in models and r["complete"] in ("0", "1"), g)
        check(r["first_pass_usable"] in ("0", "1", "2", "3"), g)
        if r["first_pass_rank"]:
            check(r["first_pass_usable"] == "3" and r["first_pass_rank"] in ranks, g)
        if g not in done:
            check(target == "kimi-k2.8-preview" and
                  not any(r[k] for k in ("rank_1", "rank_2", "rank_3", "first_choice")), g)
            continue
        check(all(r[f"rank_{n}"] in ranks for n in (1, 2, 3)), g)
        p = predictions[g]
        choices = [p[key] for key in ("first", "second", "third")]
        check(len(set(choices)) == 3 and all(c in models for c in choices), g)
        check(r["first_choice"] == choices[0], g)
        check((choices.index(target) + 1 if target in choices else 4)
              == min(int(r["rank_3"]), 4), g)
        family += models[choices[0]]["family"] == models[target]["family"]
        confidence = float(p["confidence"])
        check(0 <= confidence <= 1, g)
        hit = int(choices[0] == target)
        bins[min(9, int(confidence * 10))] += confidence - hit
        band = int(confidence >= 0.8) + int(confidence >= 0.9)
        bands[band, "n"] += 1
        bands[band, "hits"] += hit

    n = len(done)
    print(f"Fingerprint: {n}/{len(rows)} complete, 88 of 89 versions covered")
    for k, expected in enumerate(((143, 164, 4), (158, 171, 3), (166, 174, 0)), 1):
        counts = Counter(r[f"rank_{k}"] for r in done.values())
        one, three = counts["1"], sum(counts[i] for i in ("1", "2", "3"))
        check((one, three, counts["rejected"]) == expected, f"Reply count {k}")
        print(f"{k} | Top 1 {one}/{n} ({one/n:.1%}) | Top 3 {three}/{n} ({three/n:.1%})",
              "| rejected", counts["rejected"])
    check(family == 174, "Family matches")
    ece = sum(abs(v) for v in bins) / n
    check(round(ece * 100, 2) == 5.33, "Calibration error")
    rates = [(bands[i, "hits"], bands[i, "n"]) for i in range(3)]
    check(rates == [(9, 14), (3, 6), (154, 158)], "Confidence bands")
    print(f"Family {family}/{n} | ECE {ece*100:.2f} pp | bands", rates)
    usable = sum(r["first_pass_usable"] == "3" for r in rows.values())
    first = sum(r["first_pass_rank"] == "1" for r in rows.values())
    check((usable, first) == (109, 101), "First attempts")
    print(f"All planned: {one}/{len(rows)} ({one/len(rows):.1%})")
    print(f"First attempt: {usable} usable, {first}/{len(rows)} ({first/len(rows):.1%})")
    for model in ("claude-sonnet-5.6", "claude-opus-5.6", "gpt-6.3-astra", "deepseek-v4.1-flash-1214"):
        own = [r for r in done.values() if r["expected_model"] == model]
        others = [r for r in done.values() if r["expected_model"] != model]
        counts = [(sum(r["first_choice"] == model for r in group), len(group))
                  for group in (own, others)]
        check(counts == [(2, 2), (0, 176)], model + " first-place counts")
        print(model, "first in own tests, first in other tests", counts)
    check_overlap(models, done)


def content():
    rows = read("content-2026-12-22.csv")
    for col in ("sample_id", "input_sha256"):
        check(len({r[col] for r in rows}) == len(rows) == 160, col)
    print("Content: cohort | AI flagged | AI uncertain | AI below 40 | "
          "human flagged | human uncertain | human below 40 | mean ms")
    for group in ("zh-web", "en-web", "en-pairs-a", "en-pairs-b", "all"):
        subset = [r for r in rows if group == "all" or r["cohort"] == group]
        counts = []
        for label in ("ai", "human"):
            scores = [int(r["score"]) for r in subset if r["label"] == label]
            check(len(scores) == (80 if group == "all" else 20), group)
            check(all(0 <= s <= 100 for s in scores), group)
            counts.extend((sum(s >= 60 for s in scores), sum(40 <= s < 60 for s in scores),
                           sum(s < 40 for s in scores)))
        print(group, *counts, round(mean(int(r["analysis_ms"]) for r in subset)))
    return rows


def verify_pairs(rows, path):
    records = {x["id"]: x for x in map(json.loads, path.read_text(encoding="utf-8").splitlines())}
    pairs = [r for r in rows if r["cohort"].startswith("en-pairs-")]
    for row in pairs:
        sid = row["sample_id"]
        item = records[sid]
        check(item["kind"] == row["label"] and item["split"] == "test", sid)
        check(hashlib.sha256(item["text"].encode("utf-8")).hexdigest() == row["input_sha256"], sid)
        original = item
        if item["kind"] == "ai":
            check(item["source"]["condition"] == "plain", sid)
            check(item["source"]["model"] == row["generator"], sid)
            original = records[item["source"]["human_id"]]
        check(original["source"]["url"] == row["source_url"], sid)
        check(original["source"]["date"][:10] == row["source_date"] < "2018-01-01", sid)
    print("Tool Benchmarks inputs verified", len(pairs))


if __name__ == "__main__":
    fingerprint()
    if sys.argv[1:] == ["--fingerprint"]:
        sys.exit(0)
    results = content()
    if len(sys.argv) == 2:
        verify_pairs(results, Path(sys.argv[1]))
