"""Verify the published chess tables offline with Python 3.10 or newer."""

import csv
import re
from collections import Counter
from pathlib import Path


def rows(name):
    with Path(__file__).with_name(name + ".csv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def unique(items, *fields):
    result = {tuple(item[k] for k in fields): item for item in items}
    assert len(result) == len(items)
    return result


def score(line, moves):
    return int(line.split()[::2] == moves)


boards = unique(rows("boards"), "puzzle_id")
assert len({b["starting_fen"] for b in boards.values()}) == len(boards) == 67
assert Counter(b["level"] for b in boards.values()) == {"1": 30, "2": 16, "3": 11, "4": 10}
sources = unique(rows("sources"), "run")
assert len(sources) == 7
blind = unique(rows("blind-runs"), "run", "puzzle_id")
retry = unique(rows("flash-retests"), "run")
assert len(blind) == 310 and len(retry) == 44
attempts = unique(rows("attempts"), "puzzle_id", "model", "effort")
assert len(attempts) == 67 * 13
assert len({(m, e) for _, m, e in attempts}) == 13
missing = [
    key for key, a in attempts.items()
    if a["status"] not in ("correct", "incorrect") or a["score"] not in ("0", "1")
]
assert not missing, f"Unscored results: {missing}"

single = {}
batches = rows("flash-single-runs")
assert len(unique(batches, "run", "round", "attempt")) == 241
assert sum(bool(row["move"]) for row in batches) == 124
for row in batches:
    run, pid = row["run"], row["puzzle_id"]
    model_id, effort = row["model"], row["effort"]
    model, code = {
        "deepseek-v4.1-flash-1214": ("DeepSeek V4.1 Flash", "ds"),
        "glm-5.3-flash": ("GLM 5.3 Flash", "glm"),
    }[model_id]
    assert run == f"single-{code}-{effort}-{pid}"
    source = retry[row["previous_run"],]
    assert (model_id, effort) == (source["model"], source["effort"])
    assert pid in source["puzzle_ids"].split()
    assert row["requested_thinking_tokens"] == source["requested_thinking_tokens"]
    item = attempts[pid, model, effort]
    assert row["prompt"] in ("standard", "short", "clock")
    assert item["source"] == "claude-code-cli"
    assert item["requested_thinking_tokens"] == row["requested_thinking_tokens"]
    first = boards[pid,]["solution_with_reply"].split()[0]
    kept = source["follow_up_stop"] == "max_tokens"
    assert kept or source["first_stop"] == "max_tokens"
    moves = single.setdefault(run, [first] if kept else [])
    assert int(row["round"]) == len(moves) + 1 <= 2
    if moves:
        assert moves == [first]
    else:
        assert row["session"] == "new"
    if row["output_tokens"]:
        assert 0 < int(row["output_tokens"]) <= int(row["max_output_tokens"])
    else:
        assert row["stop_reason"] == "incomplete" and not row["move"]
    if not row["move"]:
        assert row["stop_reason"] in ("max_tokens", "end_turn", "incomplete")
    else:
        assert row["stop_reason"] == "end_turn" and row["move"]
        assert item["run"] == run
        moves.append(row["move"])

assert len(single) == 82

claude = unique(rows("claude-runs"), "run")
measured_moves = {}
for (run,), batch in claude.items():
    ids = batch["puzzle_ids"].split()
    moves = batch["moves"].split()
    assert batch["model_id"] == batch["model"].lower().replace(" ", "-").replace(".", "-")
    assert batch["stop_reason"] == "end_turn" and batch["effort"] in ("low", "high")
    assert 0 < int(batch["output_tokens"]) <= int(batch["max_output_tokens"])
    assert int(batch["input_tokens"]) > 0
    if batch["round"] == "single":
        pid, = ids
        key = pid, batch["model"], batch["effort"]
        assert attempts[key]["source"] == "claude-cc"
        assert attempts[key]["run"] == run and attempts[key]["batch_size"] == "1"
        assert key not in measured_moves and len(moves) == 2
        assert all(re.fullmatch(r"[a-h][1-8][a-h][1-8][qrbn]?", m) for m in moves)
        opener, _, _ = boards[pid,]["solution_with_reply"].split()
        measured_moves[key] = moves if moves[0] == opener else moves[:1]
        continue
    assert len(ids) == len(set(ids)) == len(moves)
    for pid, move in zip(ids, moves):
        key = pid, batch["model"], batch["effort"]
        assert attempts[key]["source"] == "claude-cc"
        if batch["round"] == "1":
            assert attempts[key]["run"] == run
            assert int(attempts[key]["batch_size"]) == len(ids)
            assert key not in measured_moves
            measured_moves[key] = [move]
        else:
            assert batch["round"] == "2" and run.endswith("-r2")
            assert attempts[key]["run"] == run[:-1] + "1"
            assert measured_moves[key] == boards[pid,]["solution_with_reply"].split()[:1]
            measured_moves[key].append(move)
assert sum(boards[pid,]["origin"] == "generated" for pid, _, _ in measured_moves) == 152

for (pid, model, effort), a in attempts.items():
    b = boards[pid,]
    assert a["level"] == b["level"]
    line = b["solution_with_reply"]
    moves = [a[k] for k in ("first_move", "follow_up_move") if a[k]]
    status, run = a["status"], a["run"]
    assert run
    if a["source"] == "claude-cc":
        assert moves == measured_moves[pid, model, effort]
    elif a["source"] == "chessbench-v2":
        source = sources[run,]
        assert source["model"] == model and source["effort"] == effort
        assert b["origin"] == "lichess"
    elif a["source"] == "gpt-blind":
        measured = blind[run, pid]
        assert measured["moves"] == " ".join(moves)
        assert measured["model"] == model and measured["effort"] == effort
    else:
        assert a["source"] == "claude-code-cli"
        if run.startswith("single-"):
            assert moves == single[run]
            assert a["batch_size"] == "1"
        elif run.startswith("retest-"):
            assert pid in retry[run,]["puzzle_ids"].split()
    assert a["first_move"], (pid, model, effort)
    assert all(re.fullmatch(r"[a-h][1-8][a-h][1-8][qrbn]?", m) for m in moves)
    expected = 2 if len(line.split()) == 3 and moves[0] == line.split()[0] else 1
    assert len(moves) == expected, (pid, model, effort)
    assert int(a["score"]) == score(line, moves) == int(status == "correct")

calibration = {}
for (_, pid), row in blind.items():
    board = boards[pid,]
    assert row["current_level"] == board["level"]
    if row["reason"] == "max_tokens":
        assert not row["moves"] and not row["score"]
        continue
    assert int(row["score"]) == score(board["solution_with_reply"], row["moves"].split())
    if row["phase"] == "calibration" and board["level"] in ("3", "4"):
        calibration.setdefault(pid, []).append(int(row["score"]))
assert len(calibration) == 21
for pid, hits in calibration.items():
    assert len(hits) in (4, 6)
    assert boards[pid,]["level"] == ("3" if sum(hits) * 2 >= len(hits) else "4")

archive = unique(rows("results"), "puzzle_id")
moves = unique(rows("original-moves"), "puzzle_id", "run")
assert len(archive) == 44 and len(moves) == 308
columns = {a["model"] + " " + a["effort"] for a in sources.values()}
for row in archive.values():
    assert set(row) == {"puzzle_id", "level", "misses"} | columns
    assert int(row["misses"]) == sum(row[k] != "2" for k in columns)
for (pid, run), a in moves.items():
    expected = a["solution_with_reply"].split()[::2]
    played = a["recorded_result"].split()
    points = 0
    for x, y in zip(expected, played):
        if x != y:
            break
        points += 1
    column = a["model"] + " " + a["effort"]
    assert run and (run,) in sources
    assert int(archive[pid,][column]) == points
    assert int(a["correct_strict"]) == int(points == 2)
    if (pid,) in boards:
        assert boards[pid,]["starting_fen"] == a["starting_fen"]
        assert boards[pid,]["solution_with_reply"] == a["solution_with_reply"]
        active = attempts[pid, a["model"], a["effort"]]
        if active["source"] == "claude-cc":
            assert played == ["n/a"] and claude[active["run"],]["round"] in ("1", "single")
            continue
        assert active["run"] == run
        assert [x for x in played if x not in ("cut", "n/a")] == [
            active[k] for k in ("first_move", "follow_up_move") if active[k]
        ]
print(f"Verified 67 boards, 871 cells, {len(claude)} Claude batches, {len(single)} Flash rechecks, 310 blind-run rows and 308 archived attempts.")
