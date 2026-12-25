# GLM-5.4 vs. Claude Fable 5.2

GLM-5.4 opened 19 of 36 replies with **217, 43, 308**. Claude Fable 5.2 used the same opening seven times.

[Explore the interactive GLM-5.4 fingerprint](https://aimodeltester.com/models/glm-5-4)

## Compare the reference replies

GLM-5.4 answered 36 prompts through the Z.ai Coding Plan on November 23, 2026. Fable answered the same prompts through Anthropic on OpenRouter on November 9. Both runs used the same system instructions and requested lengths.

| Measurement | GLM-5.4 | Fable 5.2 |
| --- | ---: | ---: |
| First pick was 217 | 31 | 13 |
| Returned the requested count | 34 | 9 |
| Repeated picks | 244 | 17 |

Group [replies.csv](replies.csv) by model. Count rows where `first` is 217, compare `requested` with `returned`, and sum `repeats`. We kept up to the requested number of picks from each reply. Each occurrence after the first in that reply adds one repeat.

[distributions.csv](distributions.csv) records number counts, opening counts and absolute gaps between consecutive picks. GLM-5.4 chose 12 and 205 exactly 40 times each. [fingerprints.json](fingerprints.json) contains the chart and replay data, with GLM-5.4 as the primary model.

## Replay the change of leader

Match the same three model IDs in [replay.csv](replay.csv) and [without-first.csv](without-first.csv). We removed the opening pick from each list after applying the length cutoff. In Set 2, select Fable, GLM, Fable. All three lists originally began with 217.

| Set 2 | GLM-5.4 | Fable 5.2 |
| --- | ---: | ---: |
| Keep the first pick | 49.0% | 50.1% |
| Remove the first pick | 55.4% | 44.2% |

This was the only change of leader across 16 combinations. With three GLM-5.4 replies in Set 2, its score stayed at 99.9%.

[ranks.csv](ranks.csv) tracks each independent test after one, two and three replies. The [December 22 benchmark](../benchmark-2026-12-22-89-models.csv) compares 89 candidates. GLM-5.4 won both three-reply tests, with Fable second in each. The mixed combinations reuse the recorded replies.

Run `python ../verify-kimi-glm.py` from this directory to check the study files.
