# Gemini 4 Neon and Gemini 4 Hydrogen

[89-model benchmark](../benchmark-2026-12-22-89-models.csv)

## Measurements by prompt

[replies.csv](replies.csv) contains four runs of the same 36 prompts per model. Pair rows by run and prompt. Both models received the same instructions, prompt and target length in each pair. The OpenRouter routes in order were Vertex AI global, Google AI Studio, Vertex AI global and Vertex AI US. All Neon runs took place on November 19, 2026. Hydrogen's first run was on November 12 and the other three on November 19 (UTC).

For each list, keep at most the requested number of integers. Count every occurrence of a number after its first appearance in that list as a repeat. Positions start at one. A blank first_repeat_at means the list contained only unique values. The final 50 positions use the full list history, including earlier picks outside that window. Gaps are absolute differences within a list.

| Across 144 replies per model | Neon | Hydrogen |
| --- | ---: | ---: |
| Integers kept | 42,336 | 42,336 |
| Exact lengths | 143 | 143 |
| Repeated picks | 1,116 | 502 |
| Repeats in the first 100 positions | 5 | 3 |
| Repeats in the last 50 positions | 902 | 446 |
| Lists with no repeats | 27 | 51 |
| Lists starting with 214 | 35 | 10 |
| Occurrences of 319 | 210 | 161 |

Sum repeats by model and prompt over all four runs. Neon had more repeats on 33 of 36 prompts. Hydrogen had more on prompts 6, 7 and 9. For the chart data in [fingerprints.json](fingerprints.json), primary is Neon. The frequency and openings arrays start at number 1. The steps array starts at gap 0.

## Independent rankings and replay

[holdout.csv](holdout.csv) records six additional replies per model, all accepted on attempt one. For the original two groups of three, filter the benchmark by expected_model and compare rank_1 through rank_3. Each column adds one more reply in the recorded order.

For [replay.csv](replay.csv), select a group and one model per position. Each of the eight choices per group reuses those recorded replies. In group 1, Hydrogen, Neon, Hydrogen ranked Gemini Helium first at 59.9%. [without-first.csv](without-first.csv) removes the first kept number from each reply and scores the remaining numbers in order. Join by group and all three model IDs. The winner stayed the same in all 16 rows.
