# Gemini 4 Hydrogen and Gemini 4 Carbon

In the first set, putting Carbon in one of three Hydrogen slots produced three different matches. In slot 1, Gemini 4 Neon ranked first at 76.7%. In slot 2, Hydrogen led at 62.2%. In slot 3, Gemini Helium led at 33.0%. Hydrogen won all three corresponding trials in Set 2.

## Measurements by prompt

[replies.csv](replies.csv) covers four runs of the same 36 prompts per model. Join the two models by run and query. Run 1 used OpenRouter with Vertex AI US on November 10, 2026 for Carbon and Vertex AI global on November 12 for Hydrogen. Both used Google AI Studio, Vertex AI global and Vertex AI US through OpenRouter for runs 2, 3 and 4 on November 19. Dates are UTC.

For each reply, keep the first requested number of parsed picks. Hydrogen returned 500 for a target of 314 on query 23 of run 1. The other 287 replies met their targets. Subtract distinct from kept to count repeats. The opening is the first retained pick. Each count column covers all retained positions including the opening.

[distributions.csv](distributions.csv) gives two histograms over 1 to 355 for openings and picks and one over 0 to 354 for absolute differences between neighbors. Each model supplied 144 openings, 42,336 picks and 42,192 steps. Steps stop at the end of each reply. Small steps include differences of 0 through 20. Hydrogen started with 42 in 30 lists and Carbon in zero, yet their overall counts for 42 were 141 and 139.

## Two independent sets per model

[probes.csv](probes.csv) records the 12 selected replies from the [December 30 benchmark](../benchmark-2026-12-30-90-models.csv). The evaluation report selected attempt 1 for Hydrogen and attempt 2 for Carbon. Join by group and slot to compare answers to identical prompts. The three requested counts total 937 in Set 1 and 916 in Set 2.

[replay.csv](replay.csv) lists all eight source assignments per group. Match the group and three reply columns in [without-first.csv](without-first.csv) to compare each result after dropping the first pick from each capped list. The rankings use 90 candidates. Confidence values are percentages rounded to one decimal place. Only Set 1 with Hydrogen, Hydrogen, Carbon changed winners. Helium fell from first to third and Carbon rose from third to first.

## Reproduction

Download the five CSV files with [verify.py](verify.py) and run `python verify.py` with Python 3. The checks cover paired measurements, histogram totals, selected replies, rankings and all 16 before-and-after comparisons.

To recalculate the rankings, use [Dubias revision 2d9c0380](https://github.com/Ikaleio/lm-detector/tree/2d9c038000022b45e62e81ee6d5802a5edd2fbc0). Use the selected sample IDs and attempts from `holdout/report/latest.json` to select the records in `holdout/samples.jsonl`. Keep the three prompts in report order. Score each assignment with the shared detector and its matching bank. For the second pass remove the leading value of each capped sequence and keep the original requested counts.
