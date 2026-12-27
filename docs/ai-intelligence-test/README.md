# AI Intelligence Test

[Try the chess test](https://aimodeltester.com/ai-intelligence-test) · [67 boards](boards.csv) · [Results by board and model](attempts.csv) · [Original 44-board scores](results.csv)

## Current chess set · December 28, 2026

The test draws eight boards. A mixed draw uses two per level. The table covers six models at 13 settings. A model can earn a rank only when it has a score on all eight boards in the draw.

| Level | Boards | Task |
| --- | ---: | --- |
| 1 | 30 | Back-rank mate in one. Half of each draw uses words and half uses FEN. |
| 2 | 16 | Mate in one from FEN. Each draw includes equal numbers of two-rook ladder mates and Lichess positions. |
| 3 | 11 | Find both moves. The calibration agents completed at least half their attempts on each board. |
| 4 | 10 | Find both moves. The calibration agents completed fewer than half their attempts on each board. |

[boards.csv](boards.csv) gives the starting FEN, text description where applicable, full solution and follow-up FEN. In a three-ply solution the middle move belongs to the opponent. To reproduce the score, compare the recorded moves with the first and third moves of the solution. A wrong opener ends the attempt.

The website asks for all eight answers in one message. For Levels 3 and 4 the prompt gives the opponent's reply up front. Each answer contains the model's two moves separated by a space. Most reference runs on these puzzles used a different procedure. Models received an updated board after a correct opener. The Opus High recheck on bbc6W used one prompt. A score comparison across these two procedures cannot isolate the effect of the model alone.

## What the comparison covers

[attempts.csv](attempts.csv) has one row per board and model setting. All **871 combinations** have a complete result, covering 67 boards at 13 settings. Scores are 1 for a complete solution and 0 for a submitted wrong move. Only compare scores on the same set of boards.

| Source | Coverage | How to check |
| --- | --- | --- |
| ChessBench v2 | 200 scores from 29 Lichess positions | [Source runs](sources.csv) include the original files at a pinned revision. Match puzzle ID, starting FEN and solution. The 29 boards include 21 from the previous set and eight additional mates in one. |
| GPT blind runs | 114 attempts, three settings on 38 locally generated boards | Match the run ID and puzzle ID in [blind-runs.csv](blind-runs.csv). For repeated boards we use the first attempt. |
| Claude via CC API | 155 attempts, four settings | [Claude runs](claude-runs.csv) include the ordered puzzle IDs, UCI moves, requested output cap and token usage for each scored batch. |
| Flash via Claude Code CLI | 402 attempts, six settings on all 67 boards | The CLI called DeepSeek V4.1 Flash (deepseek-v4.1-flash-1214) and GLM 5.3 Flash (glm-5.3-flash) through Ant Digital. Off disables thinking. Low and High request the named effort. [Earlier hard-board retries](flash-retests.csv) give the output caps and stop reasons. |

ChessBench ran one puzzle per request. Our local runs used groups of one to eight boards with tools and web search disabled. We read UCI coordinates in order, including unambiguous coordinates inside objects or single-item arrays. We kept the first scorable Flash result, retrying incomplete responses in smaller groups or with a higher output limit. Requested budgets are separate from observed output token counts. A timeout or truncation alone cannot establish whether a model can solve a board.

## Claude results on the 38 generated boards

All four settings solved all 38 new positions. Each setting received the same five groups of 8, 8, 8, 8 and 6 positions in the same order. The output column counts tokens across those five requests, including reasoning. The last two columns combine the new results with earlier runs and the scored rechecks.

| Requested model | Effort | New boards | Output tokens | Levels 3 and 4 | All boards |
| --- | --- | ---: | ---: | ---: | ---: |
| Claude Opus 5.6 | low | 38/38 | 3,869 | 13/21 | 59/67 |
| Claude Opus 5.6 | high | 38/38 | 35,886 | 15/21 | 61/67 |
| Claude Sonnet 5.6 | low | 38/38 | 3,528 | 1/21 | 47/67 |
| Claude Sonnet 5.6 | high | 38/38 | 21,332 | 3/21 | 49/67 |

We used local Claude Code CLI 2.1.346 in bare mode with no tools and a fresh session per batch. The CLI sent Messages requests with adaptive thinking and the selected effort through CC API. The model IDs are the names reported by that relay. Each CLI invocation used `--bare`, `--no-session-persistence` and the specified `--effort`. For the 38 generated boards the output limits were 4,096 tokens on Low and 16,384 on High. To replay a batch, take the positions from boards.csv in the order listed in claude-runs.csv and use the test's first-round instructions with the matching batch size.

Three archived Opus replies were unparseable. We kept the original entries in [original-moves.csv](original-moves.csv) and scored the first complete recheck for each board at the same effort. On 7Ca0q (High) and nhMPv (Low), Opus played the second move of the solution first. Both count as incorrect.

On bbc6W (High), earlier requests timed out or reached output limits of 16,384, 32,768 and 65,536 tokens without a usable move. The first single-prompt attempt also reached its 16,384 token cap. We rechecked this board using a blitz instruction and a 98,304-token limit. The clock was a prompt instruction, with no ten-second timeout enforced. The prompt supplied the opponent move and asked for both moves together. The single row in [claude-runs.csv](claude-runs.csv) preserves the full answer. The scored attempt ends at the first wrong move. Opus returned `e3h6 h6h7` and scored 0/1.

The single-board prompt was

```text
Solve this chess puzzle in one reply. Do not search the web or use tools.
For two moves, find your best first move, assume the stated opponent reply, then find your best next move. Return only your two moves in one string separated by a space. Omit the opponent move.
Two moves. Opponent replies f8h7 after your first move. Starting FEN 5nr1/p3k1pR/1p1qppP1/3p4/2rP4/2P1QP2/P2B2K1/4R3 w - - 6 31
Blitz chess. You have 10 seconds on the clock. Make your best guess now without a long search. Return only a JSON array with one lowercase UCI string, e.g. ["e2e4 g1f3"].
```

## Flash results after individual rechecks

We revisited 82 unanswered entries on the two-move puzzles using Claude Code CLI with tools disabled and Ant Digital's Messages endpoint. We kept the original model IDs, Low and High settings, and requested thinking budgets of 7,424 and 11,520 tokens. We asked one position at a time. For the four entries with a correct first move we kept that move and requested only the follow-up. We scored the first complete answer, including wrong moves.

Each entry in [flash-single-runs.csv](flash-single-runs.csv) links to its earlier batch in [flash-retests.csv](flash-retests.csv). The 82 additional scores include 30 correct and 52 incorrect solutions. Of the 241 accepted requests, 124 returned usable moves, 114 reached the output cap, two ended without a usable move and one timed out locally. An additional request for a 163,840-token output cap returned HTTP 400 and is excluded from the table. The output limit includes reasoning. The requested thinking budget does not tell us how many reasoning tokens the provider actually used.

| Model | Effort | Level 1 | Level 2 | Level 3 | Level 4 | All boards |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| DeepSeek V4.1 Flash | high | 30/30 | 15/16 | 5/11 | 4/10 | 54/67 |
| DeepSeek V4.1 Flash | low | 30/30 | 16/16 | 6/11 | 1/10 | 53/67 |
| DeepSeek V4.1 Flash | off | 24/30 | 4/16 | 0/11 | 0/10 | 28/67 |
| GLM 5.3 Flash | high | 30/30 | 15/16 | 4/11 | 3/10 | 52/67 |
| GLM 5.3 Flash | low | 30/30 | 16/16 | 6/11 | 1/10 | 53/67 |
| GLM 5.3 Flash | off | 29/30 | 4/16 | 0/11 | 0/10 | 33/67 |

Each round uses a single FEN. Each row reports the output cap and stop reason. A blank move means that no single usable move was recorded. If a request timed out before the final usage event, the token count is empty. The individual retries and the original group tests have different conditions. We kept the requested effort constant for each entry while varying the total output cap and, in some retries, asking for a shorter calculation.

### Single-board prompts

The system message was `You are a chess puzzle solver. Follow the user instructions exactly.` The first line of the user message depends on the round.

- Round 1 uses `Round 1. Find the best first move in this chess position. <starting_fen>`
- Round 2 uses `Round 2. After <first_move> the opponent played <reply>. Find the best next move in the updated position. <follow_up_fen>`

The second line was `Do not search the web or use tools. <instruction> Give your best move even if unsure. Return only a JSON array with one lowercase UCI move, e.g. ["e2e4"].`

The prompt column identifies the instruction used for each request.

- `standard` used “Keep analysis brief.”
- `short` used “Time limit: use at most N tokens of reasoning. Stop after a short calculation and commit to one move.” N was 1,200 on Low and 2,500 on High.
- `clock` used “You are playing bullet chess with 2 seconds left. Think for under 300 tokens. Pick your best move by intuition now, without lengthy variations or proof.” The wording did not impose a two-second timeout. This prompt produced one scored first move on f7NfX for DeepSeek High, which was incorrect.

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

Run `python verify.py` from this directory to check board coverage, recompute scores and compare the 308 archived records with the archived scores. [original-moves.csv](original-moves.csv) preserves the original move strings, including `cut` for truncation and `n/a` for an unusable reply. The original archive used strict scoring for these cases. The current table leaves an incomplete reply unscored unless a separate run supplied a complete move sequence.

## Archive · December 26, 2026

The following study describes the original 44-board selection and its original level numbers. The files above describe the current draw.

[Results by puzzle](results.csv) · [ChessBench v2 source files](https://github.com/vorahardik7/chess-bench/tree/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2) · [Lichess puzzle database](https://database.lichess.org/#puzzles)

### Selection and scoring

We reviewed the [150 ChessBench positions](https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/data/puzzles.json) on December 26, 2026. Of these, 120 required two moves from the model with a fixed opponent reply between them. The archive preserves the original 44 positions and their level labels. It includes 308 attempts at seven settings. The misses column counts failures among these seven settings.

ChessBench tested one puzzle at a time. The [AI Intelligence Test](https://aimodeltester.com/ai-intelligence-test) sends eight positions together in round one. For each correct first move, the second prompt supplies the board after the opponent's reply. Both moves must match the recorded solution to earn one point. The comparison draws on the same eight puzzle IDs for every reference run. Ties share a rank.

In [results.csv](results.csv) each model cell counts consecutive correct moves. A **0** means the first move was wrong or missing. A **1** means the model found the first move only. A **2** means it solved the puzzle. Count the cells equal to 2 to get the score. A missing or truncated continuation in the benchmark earns no point. In the interactive test, an incomplete pasted list prompts the user to paste the complete list before scoring.

### Results by difficulty

| Archive level | Misses per board across seven settings | Boards | First move right | Solved |
| --- | ---: | ---: | ---: | ---: |
| 1 | 1–2 | 12 | 76/84 | 62/84 |
| 2 | 1–3 | 11 | 64/77 | 51/77 |
| 3 | 2–4 | 12 | 65/84 | 47/84 |
| 4 | 4–6 | 9 | 34/63 | 19/63 |
| All | | 44 | 239/308 | 179/308 |

On t60P9 all seven settings found the first move. Only GPT-6.2 Astra and GPT-6.3 Astra, both on High, found the continuation. The other five chose the same wrong move.

### Reasoning effort on matched puzzles

| Model | Low | High | Both solved | Low only | High only | Neither |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Claude Opus 5.6 | 32 | 32 | 28 | 4 | 4 | 8 |
| Claude Sonnet 5.6 | 9 | 15 | 6 | 3 | 9 | 26 |
| GPT-6.3 Astra | 24 | 32 | 19 | 5 | 13 | 7 |

Claude Opus 5.6 solved 32 puzzles at each effort setting. The two sets of solutions overlapped on 28 boards. Each run solved four that the other missed, so either can lead on an eight-puzzle subset.

### Source runs and reproduction

Open a model name to inspect the individual ChessBench run behind its CSV column.

| Run | First move right | Solved |
| --- | ---: | ---: |
| [Claude Opus 5.6 · high](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/anthropic__claude-opus-5.6-high/2026-12-21T23-39-41-268Z-7290c6f1.benchmark.json>) | 36 | 32 |
| [Claude Sonnet 5.6 · high](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/anthropic__claude-sonnet-5.6-high/2026-12-21T22-33-25-586Z-923cfe6f.benchmark.json>) | 28 | 15 |
| [GPT-6.3 Astra · high](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/openai__gpt-6.3-astra-high/2026-12-11T22-13-00-540Z-252c2843.benchmark.json>) | 38 | 32 |
| [GPT-6.2 Astra · high](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/openai__gpt-6.2-astra-high/2026-11-17T18-39-52-832Z-e5b8bcf0.benchmark.json>) | 42 | 35 |
| [Claude Opus 5.6 · low](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/anthropic__claude-opus-5.6-low/2026-12-21T22-45-03-108Z-4ec7638e.benchmark.json>) | 35 | 32 |
| [Claude Sonnet 5.6 · low](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/anthropic__claude-sonnet-5.6-low/2026-12-21T21-40-03-622Z-ead316ba.benchmark.json>) | 24 | 9 |
| [GPT-6.3 Astra · low](<https://github.com/vorahardik7/chess-bench/blob/cd338d31acd9ed37a065d7585601d17bc9e46be4/src/bench/results-v2/openai__gpt-6.3-astra-low/2026-12-11T19-13-21-262Z-8b8ffad2.benchmark.json>) | 36 | 24 |

1. Match each CSV puzzle ID to `puzzleId` in the source run. Check the starting board against `currentFen`. In `expectedLine`, the first and third moves belong to the model and the middle move belongs to the opponent.
2. Count the two model moves in order, stopping at the first mismatch. Check that a value of 2 agrees with `correctStrict`. Count cells below 2 in each row to reproduce the miss count. The archive keeps the historical level labels.
3. For the effort comparison, count the rows with a 2 in both columns of each pair, then count rows with a 2 in only one column. To reproduce an archived leaderboard, filter the CSV to the eight IDs in the Lichess links under **Answers and explanations** and count the 2s in each column.

Puzzle positions come from [Lichess](https://database.lichess.org/#puzzles) under CC0. The [ChessBench repository](https://github.com/vorahardik7/chess-bench/tree/cd338d31acd9ed37a065d7585601d17bc9e46be4) provides the reference runs. The benchmark code uses the MIT license.
