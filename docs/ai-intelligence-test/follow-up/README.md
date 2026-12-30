# A second Codex run and a separate DeepSeek endpoint

December 30, 2026 · [First pass](../README.md) · [Five shared prompts](../prompts.json) · [Original replies and usage](runs.json) · [All answers](attempts.csv) · [Scores](summary.csv)

GPT-6.3 Astra High scored **37/37** on a fresh pass through the five prompts in local Codex, with **all five sheets** scoring 8/8. Its [first pass](../runs.json) scored **36/37**, with **four** perfect sheets. Across both passes, **9 of 10 sheets** scored 8/8 and **79 of 80 answers** matched the reference line. These totals include repeated positions. Each chat received all eight boards at once. On sheet 4 it changed the continuation on [J8LXs](https://lichess.org/training/J8LXs) from `g4g6` to `h6h5`. The last three sheets give the opponent’s reply before the model chooses its first move.

## Scores

**Partial Low data.** The [raw file](runs.json) contains four Ant Digital Low replies for sheets 1, 2, 3 and 5, with 8, 8, 2 and 3 matches respectively. Sheet 4 has no complete answer in this snapshot. The [slot table](attempts.csv) includes the 32 returned answers with `selected=0` for this incomplete setting. It is excluded from the 37-board comparison and mixed replay.

| Follow-up model | Effort | Sheet 1 | Sheet 2 | Sheet 3 | Sheet 4 | Sheet 5 | Distinct | First pass | Perfect mixed sets in replay |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GPT-6.3 Astra | high | 8/8 | 8/8 | 8/8 | 8/8 | 8/8 | 37/37 | 36/37 | 100.00% |
| DeepSeek V4.1 Flash 1214 (Ant Digital) | high | 8/8 | 8/8 | 4/8 | 3/8 | 2/8 | 24/37 | 28/37 | 0.00% |
| DeepSeek V4.1 Flash 1214 (Ant Digital) | off | 2/8 | 2/8 | 0/8 | 0/8 | 0/8 | 4/37 | 3/37 | 0.00% |

For Codex we repeated the same model ID and effort. For DeepSeek we changed from the official `deepseek-flash` alias to `deepseek-v4.1-flash-1214` on Ant Digital through DSH. The first-pass column for DeepSeek uses the official route at the same requested effort. The alias may resolve to a different revision. A difference between these two runs cannot establish an endpoint effect.

## Which answers changed?

| Model | Effort | Same answers out of 37 | Newly solved | Newly missed |
| --- | --- | ---: | --- | --- |
| GPT-6.3 Astra | high | 36 | `J8LXs` | None |
| DeepSeek V4.1 Flash 1214 (Ant Digital) | high | 25 | `f7NfX`, `Hsw4O` | `ZxSAC`, `7oICo`, `avNWk`, `C8Sed`, `7Ca0q`, `rFXdD` |
| DeepSeek V4.1 Flash 1214 (Ant Digital) | off | 5 | `ladder2-3`, `gCDgx`, `ladder2-7` | `ladder2-2`, `UAyvA` |

We compared the full submitted moves on the first appearance of each board by sheet number. The three duplicate boards still have both answers in [attempts.csv](attempts.csv). The first pass remains the reference for the ranking export. The two runs are kept separate throughout.

The [mixed replay](mixed-replay.csv) counts sets that would score 8/8 if every selected answer were held fixed across the 290,304 possible mixed draws. The five measured sheets use single levels. Neither the replay nor those five sheets estimate a live mixed-test success rate.

## Interrupted streams

DSH logged 5 [automatic transport retries](retries.csv) on the Ant Digital route. The transport failures returned no final answer or usage report. The [cutoff log](cutoffs.csv) covers attempts that ended at the output limit with no answer. It preserves the separate usage reports recovered from DSH session events. We reissued those prompts in fresh sessions with the same settings. The scores use the completed responses. Elapsed times refer to the successful CLI invocations. The retry counts span all attempts at each sheet and effort. The summary sums only completed replies and excludes the separate cutoff usage. Some successful CLI streams omitted usage after reconnection. The usage_source field identifies counts recovered from the matching DSH assistant message after verifying its final answer. Total billed usage may differ.

## Reproduce the runs

Use the [same CLI commands and prompts](../README.md#reproduction-details) with fresh sessions in an empty directory. For Codex CLI 0.180.0 request `gpt-6.3-astra` at High. For DSH 0.2.2-rc.1 use the [Ant Digital overlay](dsh-ant.yml), a fresh `DSH_HOME` and an `ANT_DIGITAL_API_KEY` supplied through the process environment. For High or Low, change only reasoningEffort in this overlay to high or low. The DSH provider label `deepseek-official` selects its Messages adapter. The overlay points that adapter at `https://maas-api.antdigital.com` and disables the local credential store. The requested model ID and endpoint identify the route. No model made a tool call.

Run `python verify.py` in the parent directory to recompute both studies offline. In the follow-up CSV files, `earlier_solved` and `first-pass` refer to the first single-reply measurement. The main study uses the historical archive as its earlier comparison.
