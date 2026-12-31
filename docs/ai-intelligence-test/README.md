# Eight chess puzzles in one reply

[Current 57-position study](v6/README.md) · The results below cover the previous 37-position test.

December 30, 2026 · [AI Model Tester](https://aimodeltester.com/ai-intelligence-test) · [Earlier studies](archive.md)

GPT-6.3 Astra High solved **36 of 37 positions** in Codex, including all eight on the Level 4 sheet. On the same boards, GPT-6.3 Astra Low solved **23** and GPT-6.2 Astra High solved **28**. These are results from five fixed prompts per setting. Each prompt asked for eight answers in a single reply.

[Five prompts](prompts.json) · [Original final replies and token counts](runs.json) · [Every answer](attempts.csv) · [Scores](summary.csv) · [Board positions](boards.csv) · [Verify offline](#verify-offline)

[Explore 96 harder candidate positions](challenge-bank/README.md) in a separate study. The [offline picker](challenge-bank/picker.html) can build a fresh eight-puzzle prompt from those boards.

On a [second run in local Codex](follow-up/README.md), GPT-6.3 Astra High solved **37/37**. The follow-up also includes **DeepSeek V4.1 Flash 1214 via Ant Digital** with separate replies and scores. Across both Codex High passes, nine of ten fixed sheets scored 8/8. The tables below use the first pass.

## Scores on distinct boards

The three repeated puzzles count once each. Gained and lost count changes on the same puzzle ID compared with the [earlier runs](archive-attempts.csv), restricted to the 37 boards in this study. Each row represents a model and a requested effort setting. The [summary CSV](summary.csv) also includes token counts.

| Model | Effort | Mate in one | Two moves | Total | Earlier | Gained | Lost |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GPT-6.3 Astra | high | 16/16 | 20/21 | 36/37 | 29/37 | 8 | 1 |
| GPT-6.3 Astra | low | 16/16 | 7/21 | 23/37 | 22/37 | 4 | 3 |
| GPT-6.2 Astra | high | 16/16 | 12/21 | 28/37 | 31/37 | 2 | 5 |
| DeepSeek V4.1 Flash | high | 16/16 | 12/21 | 28/37 | 24/37 | 7 | 3 |
| DeepSeek V4.1 Flash | low | 16/16 | 9/21 | 25/37 | 23/37 | 6 | 4 |
| DeepSeek V4.1 Flash | off | 3/16 | 0/21 | 3/37 | 4/37 | 1 | 2 |

GPT-6.3 Astra High solved all eight positions it missed in the earlier records. It missed one that it previously solved, [J8LXs](https://lichess.org/training/J8LXs). The model played `e3h6` correctly, then gave `g4g6` after the stated reply `e8e7`. The recorded continuation is `h6h5`.

The earlier GPT-6.3 Astra High score of 29/37 combines eight locally generated mates with [29 ChessBench results](sources.csv). ChessBench supplied one position per request and revealed the reply after a correct opener. The new prompts give the reply up front. Client, prompt, batch size and inference conditions also differ. These measurements cannot isolate the contribution of any one change.

## Five measured sheets

| Model | Effort | 1 · Level 1 | 2 · Level 1 | 3 · Level 2 | 4 · Level 3 | 5 · Level 4 |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| GPT-6.3 Astra | high | 8/8 | 8/8 | 8/8 | 7/8 | 8/8 |
| GPT-6.3 Astra | low | 8/8 | 8/8 | 4/8 | 3/8 | 2/8 |
| GPT-6.2 Astra | high | 8/8 | 8/8 | 8/8 | 3/8 | 3/8 |
| DeepSeek V4.1 Flash | high | 8/8 | 8/8 | 5/8 | 5/8 | 4/8 |
| DeepSeek V4.1 Flash | low | 8/8 | 8/8 | 4/8 | 2/8 | 4/8 |
| DeepSeek V4.1 Flash | off | 2/8 | 1/8 | 0/8 | 0/8 | 0/8 |

All six settings received the same five sheets. Each sheet used a new session in an empty working directory. The user message contained the website prompt only, with no solutions or puzzle IDs. We requested no web or tool use and checked the returned events for tool calls. No Claude retest is included.

The initial DeepSeek High attempts on sheets 3, 4 and 5 were interrupted before the CLI returned final answers or usage reports. [Session start times and status](interrupted.csv) are listed separately. We repeated those three prompts in fresh sessions at the same effort. Only completed replies enter the results. Reported usage excludes the interrupted sessions, so the totals cannot be used to determine the full cost.

Five eight-puzzle prompts are the minimum needed to cover 37 positions. The single-level pools overlap. Puzzle `9A10G` appears on sheets 3 and 4, and `tiimh` and `4GWC9` appear on sheets 4 and 5. For each repeated ID the lower sheet number supplies the leaderboard entry, independent of completion time or score. Both answers remain in [attempts.csv](attempts.csv). Among the 18 paired observations, **11** had identical answers and **3** changed score. A single pass gives limited evidence about repeatability.

Each point requires an exact match to the recorded UCI line. For a three-ply solution the model supplies moves one and three. The middle move belongs to the opponent. A wrong opener ends the scored line, even when the reply contains both moves. The column `answer` preserves the submitted moves, `scored_moves` records the portion used for comparison and `selected` flags the 222 entries used for the distinct-board scores. The scorer does not search for alternative winning lines.

The five sheet scores above come directly from each reply. A ranking reconstructed for those same eight puzzle IDs can differ on repeated boards. For example, DeepSeek High solved `tiimh` on sheet 4 and missed it on sheet 5. Sheet 5 scored 4/8 as submitted. Replaying its eight IDs with the selected moves gives 5/8.

## How much does a stated reply reveal?

In [nhMPv](https://lichess.org/training/nhMPv), Black has 33 legal first moves. Only `d4b2` allows White to play the stated reply `a1b2`. Two other boards, `3NJLr` and `avNWk`, also have just one compatible opener. The second move still has to be found. The [legal move counts](first-move-options.csv) measure how much information is in the prompt. They cannot tell us which reasoning strategy a model used.

## Mixed-sheet replay

For each setting we kept the selected answer on every board fixed and counted the possible scores across **290,304** mixed sets. This calculation involves no additional model calls.

| Model | Effort | Mean out of 8 | Sets scoring 8 | Share |
| --- | --- | ---: | ---: | ---: |
| GPT-6.3 Astra | high | 7.7143 | 207360 | 71.43% |
| GPT-6.3 Astra | low | 3.7937 | 0 | 0.00% |
| GPT-6.2 Astra | high | 5.1825 | 1792 | 0.62% |
| DeepSeek V4.1 Flash | high | 5.5873 | 7680 | 2.65% |
| DeepSeek V4.1 Flash | low | 4.5635 | 0 | 0.00% |
| DeepSeek V4.1 Flash | off | 0.3750 | 0 | 0.00% |

A fresh mixed draw picks one of eight ladder mates, one of eight other mates, two of nine Level 2 boards, two of seven Level 3 boards and one from each of two Level 4 pools of sizes three and two. We counted each combination once, ignoring order and recent-draw exclusions. The [full distribution](mixed-replay.csv) includes earlier and new answer sets. The single-level pools in [boards.csv](boards.csv) are wider for Levels 3 and 4.

GPT-6.3 Astra High missed only one Level 3 board. Of the 21 ways to pick two Level 3 boards, 15 omit it. That gives 15/21 or 71.43% perfect sets in this replay. A fresh chat may produce different answers. We did not measure the probability of a perfect score over repeated live sessions.

## Reproduction details

- Codex CLI 0.180.0 ran `gpt-6.3-astra` at High and Low and `gpt-6.2-astra` at High. Each invocation used `codex exec --ignore-user-config --ephemeral --no-read-memories --no-subagents --web-search disabled --sandbox read-only --skip-git-repo-check --disable apps -c project_doc_max_bytes=0 --model MODEL --effort EFFORT --json -`.
- DeepSeek Harness 0.2.2-rc.1 ran the official `deepseek-official` provider with model alias `deepseek-flash`. The client lists this as DeepSeek V4.1 Flash. The alias does not pin a backend revision. We ran `dsh headless --patch dsh-high.yml --json --approval-policy never -` with the [profile overlay](dsh-high.yml). For Low and Off only `reasoningEffort` changed to `low` or `'off'`. The environment used `DSH_PERMISSION_MODE=read-only` and `DSH_TELEMETRY_MODE=OFF`.
- Pass the exact text of the corresponding `prompt` in [prompts.json](prompts.json) on standard input. Keep the last assistant answer from Codex or the completed final text from DSH. Fresh runs can cost tokens and may differ from the recorded answers.
- [runs.json](runs.json) contains the CLI version, requested model and effort, sheet number, elapsed seconds, tool-call count, reported usage fields and final message. Timings include CLI startup and concurrent execution. In the summary, DSH input counts use the inputTokens field alone. Cache reads and writes are reported separately in the raw records. Codex input counts use input_tokens, which includes cached input. The two clients can count system context, cached tokens and reasoning differently. Compare usage within a client with care.
- Eight ladder mates were generated locally. The other 29 positions come from [ChessBench](https://github.com/vorahardik7/chess-bench/tree/cd338d31acd9ed37a065d7585601d17bc9e46be4) using [Lichess puzzles](https://database.lichess.org/#puzzles) under CC0. The level assignments were fixed before retesting.

## Verify offline

From this directory, run `python verify.py` with Python 3.10 or later. It requires only the standard library. It rebuilds the prompts, recomputes both sets of scores and mixed-sheet distributions, checks the earlier records and verifies that every active board has a result for every setting. To check a website data export as well, pass `--check-site PATH_TO_INTELLIGENCE_RETEST_JSON`.

To check legal moves separately, use `python first_moves.py` with the optional Python package `chess==1.11.2`. The script enumerates legal moves without a chess engine. Neither check sends requests to a model.
