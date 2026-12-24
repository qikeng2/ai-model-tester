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


def fingerprint():
    rows = read("benchmark-2026-12-22.csv")
    done = [r for r in rows if r["complete"] == "1"]
    check(len({r["group"] for r in rows}) == len(rows) == 178, "Group IDs")
    for r in done:
        choices = [r[k + "_choice"] for k in ("first", "second", "third")]
        rank = int(r["rank_3_replies"])
        expected = r["expected_model"]
        check((choices.index(expected) + 1 if expected in choices else 4)
              == min(rank, 4), r["group"])
    print("Fingerprint: complete, planned, distinct completed versions")
    print(len(done), len(rows), len({r["expected_model"] for r in done}))
    print("Replies | Top 1 | Top 3 | rejected")
    for n, col in enumerate(("rank_1_reply", "rank_2_replies", "rank_3_replies"), 1):
        counts = Counter(r[col] for r in done)
        print(n, counts["1"], sum(counts[k] for k in ("1", "2", "3")), counts["rejected"])
    print("Family matches", sum(int(r["family_match"]) for r in done))
    for model in ("claude-sonnet-5.6", "claude-opus-5.6", "gpt-6.3-astra", "deepseek-v4.1-flash-1214"):
        own = [r for r in done if r["expected_model"] == model]
        others = [r for r in done if r["expected_model"] != model]
        counts = [(sum(r["first_choice"] == model for r in group), len(group))
                  for group in (own, others)]
        check(counts == [(2, 2), (0, 174)], model + " first-place counts")
        print(model, "first in own tests, first in other tests", counts)
    print("First attempt: complete, correct",
          sum(r["first_pass_usable"] == "3" for r in rows),
          sum(r["first_pass_rank"] == "1" for r in rows))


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
    results = content()
    if len(sys.argv) == 2:
        verify_pairs(results, Path(sys.argv[1]))
