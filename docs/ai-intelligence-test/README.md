# AI Intelligence Test

[Try the chess test](https://aimodeltester.com/ai-intelligence-test) · [67 boards](boards.csv) · [Results by board and model](attempts.csv) · [Original 44-board scores](results.csv)

## Current chess set · December 27, 2026

The test draws eight boards. A mixed draw uses two per level. The table covers eight models at 16 settings. A model can earn a rank only when it has a score on all eight boards in the draw.

| Level | Boards | Task |
| --- | ---: | --- |
| 1 | 30 | Back-rank mate in one. Half of each draw uses words and half uses FEN. |
| 2 | 16 | Mate in one from FEN. Each draw includes equal numbers of two-rook ladder mates and Lichess positions. |
| 3 | 11 | Find both moves. The calibration agents completed at least half their attempts on each board. |
| 4 | 10 | Find both moves. The calibration agents completed fewer than half their attempts on each board. |

[boards.csv](boards.csv) gives the starting FEN, text description where applicable, full solution and follow-up FEN. In a three-ply solution the middle move belongs to the opponent. The second prompt includes only boards with a correct opener that require another move. To reproduce the score, compare the recorded moves with the first and third moves of the solution. A wrong opener ends the attempt.

## What the comparison covers

[attempts.csv](attempts.csv) has one row per board and model setting. Of 1,072 combinations, **718 have a score**, 85 ended at the output limit, 3 had no usable move and 266 have no run. Scores are 1 for a complete solution and 0 for a submitted wrong move. An empty score is excluded from the denominator. A first move can still appear when the follow-up was cut short. An untested cell has no run ID. Only compare scores on the same set of boards.

| Source | Coverage | How to check |
| --- | --- | --- |
| ChessBench v2 | 290 attempts, 10 settings on 29 Lichess positions | [Source runs](sources.csv) include the original files at a pinned revision. Match puzzle ID, starting FEN and solution. The 29 boards include 21 from the previous set and eight additional mates in one. |
| GPT blind runs | 114 attempts, three settings on 38 locally generated boards | Match the run ID and puzzle ID in [blind-runs.csv](blind-runs.csv). For repeated boards we use the first attempt. |
| Claude Code CLI | 402 attempts, six settings on all 67 boards | The CLI called DeepSeek V4.1 Flash (deepseek-v4.1-flash-1214) and GLM 5.3 Flash (glm-5.3-flash) through Ant Digital. Off disables thinking. Low and High request the named effort. [Hard-board retries](flash-retests.csv) give the output caps and stop reasons. |

ChessBench ran one puzzle per request. Our local runs used groups of one to eight boards with tools and web search disabled. We read UCI coordinates in order, including unambiguous coordinates inside objects or single-item arrays. We kept the first scorable Flash result, retrying incomplete responses in smaller groups or with a higher output limit. Requested budgets are separate from observed output token counts. A timeout or truncation alone cannot establish whether a model can solve a board. The generated positions have no corresponding Claude or Gemini attempts in the source runs.

## Calibration and rechecks

[blind-runs.csv](blind-runs.csv) separates calibration, supplementary runs and fresh-session rechecks. GPT-6.3 Astra Low and High each attempted the original 59 boards in 12 eight-board groups with repeats, then eight additional mates. We pooled Low and High for difficulty selection, with four or six attempts per two-move board. We used GPT-6.2 Astra High on the 38 generated positions in four groups of eight and one group of six.

The rechecks used the same boards at each effort setting. The boards came from the calibration pool. These small samples measure repeat performance on those boards.

| Model | Level | Low | High |
| --- | ---: | ---: | ---: |
| GPT-6.3 Astra | 3 | 3/8 | 7/8 |
| GPT-6.3 Astra | 4 | 1/8 | 3/8 |
| GLM 5.3 Flash, set 1 | 2 | Truncated | 8/8 |
| GLM 5.3 Flash, set 2 | 2 | Truncated | Truncated |

Level 2 still allows a perfect score. GLM Low solved 16/16 in smaller groups. Both eight-board Low runs ran out of output space at 16,384 tokens. The second High run reached 24,576 tokens.

Run `python verify.py` from this directory to check board coverage, recompute scores and compare the original 440 records with the archived scores. [original-moves.csv](original-moves.csv) preserves the original move strings, including `cut` for truncation and `n/a` for an unusable reply. The original archive used strict scoring for these cases. The current table leaves them unscored.

## Archive · December 26, 2026

The following study describes the original 44-board selection and its original level numbers. The files above describe the current draw.

[Results by puzzle](results.csv) · [ChessBench v2 source files](https://github.com/vorahardik7/chess-bench/tree/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2) · [Lichess puzzle database](https://database.lichess.org/#puzzles)

Gemini 4 Carbon on High found the first move on **44 of 44 boards**. After the opponent replied, it completed **41 of 44**. The three misses were [9Ow0J](https://lichess.org/training/9Ow0J), [bbc6W](https://lichess.org/training/bbc6W) and [t60P9](https://lichess.org/training/t60P9). An eight-puzzle draw that skips those three gives this run a perfect score.

### Selection and scoring

We reviewed the [150 ChessBench positions](https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/data/puzzles.json) on December 26, 2026. Of these, 120 required two moves from the model with a fixed opponent reply between them. We selected positions that at least two of the ten runs missed, including at least one run on High. That left 44 positions and 440 recorded attempts. The totals below cover this selected set.

ChessBench tested one puzzle at a time. The [AI Intelligence Test](https://aimodeltester.com/ai-intelligence-test) sends eight positions together in round one. For each correct first move, the second prompt supplies the board after the opponent's reply. Both moves must match the recorded solution to earn one point. The comparison draws on the same eight puzzle IDs for every reference run. Ties share a rank.

In [results.csv](results.csv) each model cell counts consecutive correct moves. A **0** means the first move was wrong or missing. A **1** means the model found the first move only. A **2** means it solved the puzzle. Count the cells equal to 2 to get the score. A missing or truncated continuation in the benchmark earns no point. In the interactive test, an incomplete pasted list prompts the user to paste the complete list before scoring.

### Results by difficulty

| Level | Misses out of 10 per board | Boards | First move right | Solved |
| --- | ---: | ---: | ---: | ---: |
| 1 | 2 | 12 | 112/120 | 96/120 |
| 2 | 3 | 11 | 94/110 | 77/110 |
| 3 | 4 | 12 | 95/120 | 72/120 |
| 4 | 5–8 | 9 | 57/90 | 34/90 |
| All | | 44 | 358/440 | 279/440 |

On t60P9 all ten settings found the first move. Only GPT-6.2 Astra and GPT-6.3 Astra, both on High, found the continuation. Five settings chose the same wrong move, two chose a different wrong move and one reply ended early.

The original mixed draw took two boards from each level. A Level 4 draw used eight of nine positions. Two of those nine are misses for Gemini 4 Carbon on High, so every Level 4 draw includes at least one of them.

### Reasoning effort on matched puzzles

| Model | Low | High | Both solved | Low only | High only | Neither |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.6 | 32 | 32 | 28 | 4 | 4 | 8 |
| Claude Sonnet 5.6 | 9 | 15 | 6 | 3 | 9 | 26 |
| GPT-6.3 Astra | 24 | 32 | 19 | 5 | 13 | 7 |
| Gemini 4 Carbon | 22 | 41 | 21 | 1 | 20 | 2 |

Claude Opus 5.6 solved 32 puzzles at each effort setting. The two sets of solutions overlapped on 28 boards. Each run solved four that the other missed, so either can lead on an eight-puzzle subset.

Gemini 4 Carbon solved 20 additional boards on High and missed one that Low solved. That exception was 9Ow0J, a Level 1 position. The net difference was 19 puzzles.

### Source runs and reproduction

Open a model name to inspect the individual ChessBench run behind its CSV column.

| Run | First move right | Solved |
| --- | ---: | ---: |
| [Claude Opus 5.6 · high](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/anthropic__claude-opus-5.6-high/2026-12-21T23-39-41-268Z-7290c6f1.benchmark.json>) | 36 | 32 |
| [Claude Sonnet 5.6 · high](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/anthropic__claude-sonnet-5.6-high/2026-12-21T22-33-25-586Z-923cfe6f.benchmark.json>) | 28 | 15 |
| [GPT-6.3 Astra · high](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/openai__gpt-6.3-astra-high/2026-12-11T22-13-00-540Z-252c2843.benchmark.json>) | 38 | 32 |
| [GPT-6.2 Astra · high](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/openai__gpt-6.2-astra-high/2026-11-17T18-39-52-832Z-e5b8bcf0.benchmark.json>) | 42 | 35 |
| [Gemini 4 Carbon · high](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/google__gemini-4-carbon-high/2026-11-13T03-31-26-004Z-ca1bf01c.benchmark.json>) | 44 | 41 |
| [Gemini 4 Neon · high](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/google__gemini-4-neon-high/2026-12-14T19-18-03-408Z-7dd0447f.benchmark.json>) | 40 | 37 |
| [Claude Opus 5.6 · low](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/anthropic__claude-opus-5.6-low/2026-12-21T22-45-03-108Z-4ec7638e.benchmark.json>) | 35 | 32 |
| [Claude Sonnet 5.6 · low](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/anthropic__claude-sonnet-5.6-low/2026-12-21T21-40-03-622Z-ead316ba.benchmark.json>) | 24 | 9 |
| [GPT-6.3 Astra · low](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/openai__gpt-6.3-astra-low/2026-12-11T19-13-21-262Z-8b8ffad2.benchmark.json>) | 36 | 24 |
| [Gemini 4 Carbon · low](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/google__gemini-4-carbon-low/2026-11-13T01-54-48-204Z-83f3b751.benchmark.json>) | 35 | 22 |

1. Match each CSV puzzle ID to `puzzleId` in the source run. Check the starting board against `currentFen`. In `expectedLine`, the first and third moves belong to the model and the middle move belongs to the opponent.
2. Count the two model moves in order, stopping at the first mismatch. Check that a value of 2 agrees with `correctStrict`. Count cells below 2 in each row to reproduce the miss count and level.
3. For the effort comparison, count the rows with a 2 in both columns of each pair, then count rows with a 2 in only one column. To reproduce an archived leaderboard, filter the CSV to the eight IDs in the Lichess links under **Answers and explanations** and count the 2s in each column.

Puzzle positions come from [Lichess](https://database.lichess.org/#puzzles) under CC0. The [ChessBench repository](https://github.com/vorahardik7/chess-bench/tree/cd338d31acd9ed37a065d7585601d17bc9e46be4) provides the reference runs. The benchmark code uses the MIT license.
