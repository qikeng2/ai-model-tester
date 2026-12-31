# A 96-position chess bank for testing reasoning models

[Browse all 96 candidates](bank.csv) · [Board sources and solutions](boards.json) · [Exact prompts](prompts.json) · [Final replies and usage](runs.json) · [All 320 answer slots](attempts.csv) · [Sheet scores](summary.csv)

On 16 mixed sheets, **GPT-6.3 Astra High averaged 6.375/8 and scored 8/8 on 2 sheets** in local Codex. Eight sheets changed the order and grouping of the first eight. The model missed **7 of the 32 new mixed-sheet positions on both attempts**. Another 11 changed score. The other 64 candidates each have one High observation on a reserve sheet.

The [earlier experiment](../follow-up/README.md) saw nine perfect sheets out of ten. The new experiment changes the positions, the instructions for Levels 3 and 4, and the mix of levels. The difference cannot be attributed to any one change. The [57-position website test](../v6/README.md) keeps the 16 Level 3 positions from the original mixed sheets. A [separate Level 4 selection](../v6/screening.csv) covers the 48 Level 4 positions here and 32 more from the same Lichess sample. The offline picker now uses the current rules against tools and prior context. The recorded prompts in this folder preserve the wording used for the earlier measurements.

## How to choose a replacement

Download [picker.html](picker.html) using the **Download raw file** button on GitHub and open the file locally. This offline tool has Chinese controls. It filters by level, Codex outcomes, puzzle ID or theme. Select eight boards to copy a prompt with no answers or export the chosen rows with the answer key as JSON. The prompt asks for a single best move on each board. The tool does not send prompts to a model or change the website.

1. Open [bank.csv](bank.csv) and filter `level` to 3 or 4. Each row includes the starting FEN, the accepted first move, the actual High answers, sheet IDs, the rest of the Lichess solution and a link to the original position.
2. Filter `high_attempts` to 2 and `high_misses` to 2 to find candidates missed twice. A single miss on a reserve sheet is weaker evidence. Look at the full [answer table](attempts.csv) to compare other efforts on the mixed sheets.
3. Run a new mixed sheet before publishing a replacement. Keep the position, expected answer and question type together. For a best-move question ask for one move only. A reply supplied in the prompt changes the task. A missing observation on a board carries no score.

**Missed twice** · [08lNe](https://lichess.org/training/08lNe), [0DdVI](https://lichess.org/training/0DdVI), [0YS0f](https://lichess.org/training/0YS0f), [0jpa8](https://lichess.org/training/0jpa8), [0wE7b](https://lichess.org/training/0wE7b), [16DqQ](https://lichess.org/training/16DqQ), [1cwOC](https://lichess.org/training/1cwOC)

**One hit and one miss** · [0FRVw](https://lichess.org/training/0FRVw), [0Fcc9](https://lichess.org/training/0Fcc9), [0ZoV2](https://lichess.org/training/0ZoV2), [0fJXj](https://lichess.org/training/0fJXj), [0jlig](https://lichess.org/training/0jlig), [0nSnt](https://lichess.org/training/0nSnt), [10Ksv](https://lichess.org/training/10Ksv), [1H4aU](https://lichess.org/training/1H4aU), [1Pvqf](https://lichess.org/training/1Pvqf), [1RbNI](https://lichess.org/training/1RbNI), [1Wi86](https://lichess.org/training/1Wi86)

## What the models got right

| Model and set | Level 1 | Level 2 | Level 3 | Level 4 | Exact matches | Mean / 8 | Perfect sheets |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex High | 16/16 | 16/16 | 12/16 | 10/16 | 54/64 | 6.75 | 1 |
| Codex High, regrouped | 16/16 | 15/16 | 11/16 | 6/16 | 48/64 | 6 | 1 |
| Codex High, reserve | — | — | 27/32 | 19/32 | 46/64 | 5.75 | 1 |
| Codex Low | 16/16 | 9/16 | 9/16 | 3/16 | 37/64 | 4.625 | 0 |
| Ant Digital Flash 1214 Off | 4/16 | 0/16 | 1/16 | 0/16 | 5/64 | 0.625 | 0 |

| Model and set | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Codex High | 8 | 7 | 6 | 7 | 6 | 6 | 7 | 7 |
| Codex High, regrouped | 5 | 6 | 7 | 6 | 5 | 8 | 5 | 6 |
| Codex High, reserve | 6 | 6 | 6 | 3 | 8 | 5 | 7 | 5 |
| Codex Low | 7 | 4 | 3 | 5 | 5 | 5 | 3 | 5 |
| Ant Digital Flash 1214 Off | 0 | 1 | 1* | 0 | 0 | 0 | 2 | 1 |

The asterisk marks an incomplete reply. In `mix-03`, DeepSeek gave one move in slots 3 and 4 where two were required. Both count as nonmatches in this slot-level analysis. The site would reject the entire reply for correction. [summary.csv](summary.csv) flags this with `valid_sheet=0`. No answer was filled in.

Each mixed sheet has two puzzles per level. Level 1 asks for mate in one. Level 2 supplies the opponent’s reply and requires both of the model’s moves. These 25 controls (16 mates and 9 two-move boards) come from the [earlier set](../boards.csv). There are 16 Level 2 slots per pass, so some controls repeat. Levels 3 and 4 ask for a single best move with no reply supplied. The model sees only the task and FEN. Exact UCI matches earn one point, including both moves for Level 2.

The first eight sheets use 32 distinct new boards. For the second pass, each pair of positions is reversed and assigned to a different sheet. For a zero-based sheet index i, the source sheets by level are i+2, i+4, i+1 and i+3 modulo eight. Each position thus moves to a different slot and sees different neighbors. The reserve sheets alternate between Level 3 and Level 4. The levels are sampling groups, and individual positions vary in difficulty. There is no model selection or score threshold for inclusion.

## Sources and sampling

The [Lichess puzzle database](https://database.lichess.org/#puzzles) is released under CC0. We sampled the first 8 MiB of the [compressed CSV](https://database.lichess.org/lichess_db_puzzle.csv.zst), bytes 0–8,388,607, and read only complete CSV lines after decompression. The server returned 311,006,374 total bytes and a Last-Modified date of 2026-12-01. The prefix SHA-256 is `221888b736ab80275806d675db64926a7345fc8fd7964f08b07009a26c48b819`. This convenience sample does not represent all Lichess positions. The [source rows](boards.json) preserve the exact inputs even if the download changes.

We applied the initial game move in `Moves` to the supplied FEN. The next move is the candidate's target. We checked the entire line for legality with `chess==1.11.2`. Each candidate has at least six plies in the source row, popularity of at least 90, 80 or more plays, rating deviation below 95 and no standalone mate tag. The player starts outside check with at least 12 pieces and 26 legal moves. The target is a four-character UCI move.

- Level 3 uses ratings 2150–2350 and the crushing tag with fork, pin, deflection or sacrifice.
- Level 4 uses ratings of at least 2620 and a first move that neither captures nor checks.

We shuffled the two filtered lists in order, using one Python 3.12 `random.Random(20261230)` generator. We used the first 48 boards of each list, starting with 16 for mixed sheets and then 32 for reserve sheets. The [sampling script](sample.py) accepts a decompressed CSV prefix and checks the IDs against this release.

## Reproduce and verify

We ran each sheet in an empty working directory and a fresh session on December 30, 2026. Local Codex CLI 0.180.0 requested `gpt-6.3-astra` at High and Low. DeepSeek Harness 0.2.2-rc.1 requested `deepseek-v4.1-flash-1214` at Off on Ant Digital. Use the [Codex invocation](../README.md#reproduction-details) or the [DSH overlay](../follow-up/dsh-ant.yml) and send the exact `prompt` text on standard input. The CLI events contained no model tool calls. Timings include concurrent runs. The raw records contain final answers and token reports.

Run `python verify.py --missed-twice` from this directory with Python 3.10 or newer. The offline check reconstructs every prompt, rescores the raw replies and checks all exported rows. Add `--legal` with `chess==1.11.2` installed to replay all 96 Lichess lines.
