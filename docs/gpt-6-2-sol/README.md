# GPT-6.2 Sol and GPT-6.2 Astra

In Set 1, the three Sol replies begin with 247, 217 and 247. Replacing the first and third lists with Astra lists preserves all three opening values and all three lengths. Sol wins the original test at 99.0%. Astra wins the replay at 96.2%. Removing the first pick from every list leaves both winners in place.

## Measurements by prompt

Each row of [replies.csv](replies.csv) represents a single response. Match rows by query number (1 through 36). Sol answered the same prompts in four batches and Astra in three. Both models used OpenRouter at low effort on November 17 and at xhigh and max on December 17, 2026. Sol also used OpenAI directly at low effort on December 30.

* Compare the opening column with 217 in each low-effort Sol batch. Each route has 15 matches. The intersection contains 10 prompt IDs.
* Kept is the smaller of the requested and parsed lengths. Subtract distinct from kept to count picks after the first appearance of a value.
* Small steps count adjacent pairs with absolute difference at most 20. Adjacent repeats have a difference of zero. Pairs never cross reply boundaries.
* [distributions.csv](distributions.csv) groups the retained picks, first picks and absolute gaps by model and value. Values range from 1 to 355 for picks and from 0 to 354 for gaps.

## Fixed tests and replays

[probes.csv](probes.csv) records the opening value and length of each of 12 held-out replies. The [December 30 benchmark](../benchmark-2026-12-30-90-models.csv) ranks 90 candidates. The two low-effort sets for Sol used OpenAI directly. The Astra sets used OpenRouter at low effort. Compare the four all-one-model rows in [replay.csv](replay.csv) with those benchmark groups.

Each of three slots takes one of two answers to the same prompt. That makes eight possible assignments per set. [without-first.csv](without-first.csv) scores the same assignments after removing one leading pick from each capped list. Rank 1 is best. Scores are percentages rounded to one decimal place. The 12 mixed assignments reuse the original samples.

## Reproduction

Download the five CSVs and [verify.py](verify.py) together and run `python verify.py` with Python 3. The script checks the published counts, slot matches, combinations and rankings. The raw replies stay outside these files.

The reference data, detector and selected evaluation attempts come from [Dubias revision 2d9c0380](https://github.com/Ikaleio/dubias/tree/2d9c038000022b45e62e81ee6d5802a5edd2fbc0). For each model and group in the holdout report, match each sample ID to its selected attempt. Preserve the three probe positions. For the second run, truncate each reply at its requested count before dropping the first value. Recompute with the same detector and original count targets.
