"""Verify the Flash study with Python 3. Optionally supply unified_reference.jsonl."""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
DEC = "deepseek-v4.1-flash-1214"
OCT = "deepseek-v4.1-flash-1017"
RUNS = {
    DEC: ("2026-12-14", "deepseek/deepseek-v4.1-flash-1017"),
    OCT: ("2026-10-17", "deepseek/deepseek-v4.1-flash"),
}
SNAPSHOT = "b956e72162d88ddf9269ddbc813dca60b136649b5c1d4ffb3942264d72fe7f63"


def check(condition, context):
    if not condition:
        raise ValueError(context)


def read(name, keys):
    with (HERE / name).open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    indexed = {tuple(r[k] for k in keys): r for r in rows}
    check(len(indexed) == len(rows), f"Duplicate key in {name}")
    return indexed


def references(rows):
    check(len(rows) == 72, "Expected 72 reference replies")
    counts = {}
    for model, (date, api_id) in RUNS.items():
        counts[model] = []
        positions = []
        total = 0
        for n in range(1, 37):
            key = (model, str(n))
            row = rows[key]
            size = int(row["returned"])
            pos = list(map(int, row["repeat_positions"].split()))
            check((row["date"], row["response_model"]) == (date, api_id), key)
            check(row["requested"] == row["returned"] == rows[DEC, str(n)]["requested"], key)
            check(pos == sorted(set(pos)) and all(1 < i <= size for i in pos), key)
            check(len(pos) == int(row["repeats"]) == size - int(row["distinct"]), key)
            if pos:
                check(1 <= int(row["original_position"]) < pos[0], key)
                check(1 <= int(row["first_repeated_value"]) <= 355, key)
            else:
                check(not row["original_position"] and not row["first_repeated_value"], key)
            total += size
            counts[model].append(len(pos))
            positions.extend(pos)
        bins = [
            sum(lo < i <= hi for i in positions)
            for lo, hi in [(0, 100), (100, 200), (200, 333)]
        ]
        result = (total, counts[model].count(0), len(positions), median(counts[model]), bins)
        expected = {
            DEC: (10584, 22, 131, 0, [0, 10, 121]),
            OCT: (10584, 4, 627, 5, [7, 99, 521]),
        }
        check(result == expected[model], model)
        print(model, "picks, unique lists, repeats, median, position bins:", result)
    pairs = list(zip(counts[DEC], counts[OCT]))
    check(pairs[19] == (0, 67) and pairs[35] == (33, 0) and pairs[16] == (49, 28), "Examples")
    check(sum(d < o for d, o in pairs) == 29, "Paired comparison")
    print(f"Repeat reduction: {1 - sum(counts[DEC]) / sum(counts[OCT]):.1%}")


def rankings():
    rows = read("rankings.csv", ["bank_id", "group", "replies_used"])
    benchmark = read("../benchmark-2026-12-22.csv", ["group"])
    check(len(rows) == 12 and len(benchmark) == 178, "Ranking row counts")
    complete = [r for r in benchmark.values() if r["complete"] == "1"]
    for model, (_, api_id) in RUNS.items():
        for group in ("1", "2"):
            final = benchmark[model + ":group-" + group,]
            check(final["complete"] == "1" and final["expected_model"] == model, model)
            for step, col in enumerate(("rank_1_reply", "rank_2_replies", "rank_3_replies"), 1):
                key = (model, group, str(step))
                r = rows[key]
                check(r["requested_model"] == r["response_model"] == api_id, key)
                check(r["rank_" + model[-4:]] == final[col], key)
                for candidate in RUNS:
                    rank = int(r["rank_" + candidate[-4:]])
                    check((rank == 1) == (r["first_choice"] == candidate), key)
                    if step == 3:
                        top = [final[k + "_choice"] for k in ("first", "second", "third")]
                        check(r["first_choice"] == top[0] and top[rank - 1] == candidate, key)
    for target, expected in [(True, (2, 2)), (False, (0, 174))]:
        sample = [r for r in complete if (r["expected_model"] == DEC) == target]
        hits = sum(r["first_choice"] == DEC for r in sample)
        check((hits, len(sample)) == expected, "Benchmark totals")
        label = "1214" if target else "other"
        print(f"Flash 1214 ranked first in {hits}/{len(sample)} groups labeled {label}")


def original_replies(path, rows):
    raw = path.read_bytes().replace(b"\r\n", b"\n")
    check(hashlib.sha256(raw).hexdigest() == SNAPSHOT, "Unexpected reference snapshot")
    prompts = {}
    verified = set()
    for record in map(json.loads, raw.splitlines()):
        model = record["model"]["id"]
        if model not in RUNS:
            continue
        check(record["request"]["model"] == RUNS[model][1], model)
        for sample in record["samples"]:
            n = str(int(sample["challenge_id"].split("-")[-1]))
            key = (model, n)
            r = rows[key]
            signature = [
                sample[k] for k in ("challenge_id", "prompt", "system_prompt", "expected_count")
            ]
            check(prompts.setdefault(n, signature) == signature, key)
            check(sample["actual_channel"] == "openrouter/deepseek", key)
            check(
                sample["started_at"][:10] == r["date"]
                and sample["response_model"] == r["response_model"],
                key,
            )
            picks = list(map(int, re.findall(r"\d+", sample["text"])))
            check(len(picks) == sample["expected_count"] == int(r["requested"]), key)
            check(all(1 <= x <= 355 for x in picks), key)
            seen, repeats = {}, []
            for i, x in enumerate(picks, 1):
                if x in seen:
                    if not repeats:
                        check(
                            (x, seen[x])
                            == (int(r["first_repeated_value"]), int(r["original_position"])),
                            key,
                        )
                    repeats.append(i)
                else:
                    seen[x] = i
            check(repeats == list(map(int, r["repeat_positions"].split())), key)
            steps = [abs(a - b) for a, b in zip(picks, picks[1:])]
            check(picks.count(353) == int(r["count_353"]), key)
            check(sum(x % 10 == 0 for x in picks) == int(r["multiples_of_ten"]), key)
            check(sum(d <= 20 for d in steps) == int(r["gap_0_20"]), key)
            check(sum(21 <= d <= 50 for d in steps) == int(r["gap_21_50"]), key)
            verified.add(key)
    check(verified == set(rows), "Missing source replies")
    print("Verified all 72 reference rows against the original replies.")


if __name__ == "__main__":
    data = read("prompts.csv", ["bank_id", "prompt"])
    references(data)
    rankings()
    if len(sys.argv) > 1:
        original_replies(Path(sys.argv[1]), data)
