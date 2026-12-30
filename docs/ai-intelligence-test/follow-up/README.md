# A second Codex run and a separate DeepSeek endpoint

December 30, 2026 · [First pass](../README.md) · [Five shared prompts](../prompts.json) · [Original replies and usage](runs.json) · [All answers](attempts.csv) · [Scores](summary.csv)

GPT-6.3 Astra High scored **37/37** on a fresh pass through the five prompts in local Codex, with **all five sheets** scoring 8/8. Its [first pass](../runs.json) scored **36/37**, with **four** perfect sheets. Each chat received all eight boards at once. On sheet 4 it changed the continuation on [J8LXs](https://lichess.org/training/J8LXs) from `g4g6` to `h6h5`. The last three sheets give the opponent’s reply before the model chooses its first move.

## Scores

| Follow-up model | Effort | Sheet 1 | Sheet 2 | Sheet 3 | Sheet 4 | Sheet 5 | Distinct | First pass | Perfect mixed sets in replay |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GPT-6.3 Astra | high | 8/8 | 8/8 | 8/8 | 8/8 | 8/8 | 37/37 | 36/37 | 100.00% |
| DeepSeek V4.1 Flash 1214 (Ant Digital) | off | 2/8 | 2/8 | 0/8 | 0/8 | 0/8 | 4/37 | 3/37 | 0.00% |

For Codex we repeated the same model ID and effort. For DeepSeek we changed from the official `deepseek-flash` alias to `deepseek-v4.1-flash-1214` on Ant Digital through DSH. The first-pass column for DeepSeek uses the official route at the same requested effort. The alias may resolve to a different revision. A difference between these two runs cannot establish an endpoint effect.

## Which answers changed?

| Model | Effort | Same answers out of 37 | Newly solved | Newly missed |
| --- | --- | ---: | --- | --- |
| GPT-6.3 Astra | high | 36 | `J8LXs` | None |
| DeepSeek V4.1 Flash 1214 (Ant Digital) | off | 5 | `ladder2-3`, `gCDgx`, `ladder2-7` | `ladder2-2`, `UAyvA` |

We compared the full submitted moves on the first appearance of each board by sheet number. The three duplicate boards still have both answers in [attempts.csv](attempts.csv). The first pass remains the reference for the ranking export. The two runs are kept separate throughout.

The [mixed replay](mixed-replay.csv) counts sets that would score 8/8 if every selected answer were held fixed across the 290,304 possible mixed draws. The five measured sheets use single levels. Neither the replay nor those five sheets estimate a live mixed-test success rate.

## Reproduce the runs

Use the [same CLI commands and prompts](../README.md#reproduction-details) with fresh sessions in an empty directory. For Codex CLI 0.180.0 request `gpt-6.3-astra` at High. For DSH 0.2.2-rc.1 use the [Ant Digital overlay](dsh-ant.yml), a fresh `DSH_HOME` and an `ANT_DIGITAL_API_KEY` supplied through the process environment. The DSH provider label `deepseek-official` selects its Messages adapter. The overlay points that adapter at `https://maas-api.antdigital.com` and disables the local credential store. The requested model ID and endpoint identify the route. No model made a tool call.

Run `python verify.py` in the parent directory to recompute both studies offline. In the follow-up CSV files, `earlier_solved` and `first-pass` refer to the first single-reply measurement. The main study uses the historical archive as its earlier comparison.
