# Claude Opus 5.6 vs. Sonnet 5.6 — a fingerprint comparison

**AI Model Tester · December 22, 2026 data**

[Explore the Claude Opus 5.6 fingerprint analysis](https://aimodeltester.com/models/claude-opus-5-6) · [Test your chatbot](https://aimodeltester.com/) · [Test an API endpoint](https://aimodeltester.com/api-key-tester)

Ask both models for 329 integers. In [prompt 12](lengths.csv), Opus returned 349 and Sonnet returned 302. That 47-number gap was the largest in this sample. How often did the difference go the same way?

We paired the replies by prompt and counted the integers in each. **Opus returned more numbers on 31 of 36 prompts.** Sonnet returned more on three, and the models tied on two. Across all 36 pairs, the median difference was 9.5 numbers in favor of Opus.

## Which model followed the requested length?

Each prompt asked for 218 to 333 integers in the range 1–355. We counted each reply before applying the detector’s length cap. The median Opus reply went seven numbers over its target. The median signed difference for Sonnet was zero.

| Compared with the requested count | Opus 5.6 | Sonnet 5.6 |
| --- | ---: | ---: |
| More | 32 | 5 |
| Exact | 3 | 18 |
| Fewer | 1 | 13 |
| Total replies | 36 | 36 |

The two questions measure different things. On prompt 2, both models exceeded the target of 233. Opus produced 241 numbers and Sonnet produced 236. That pair counts once for each model in the first row, and once for Opus in the head-to-head comparison.

## What does the fingerprint capture?

AI Model Tester uses up to the requested number of values from each reply. On prompt 12, that leaves 329 values for Opus and 302 for Sonnet. We counted how often each number occurred and how far consecutive values moved within each reply. For example, 17 followed by 96 contributes one step of size 79.

| Measurement after the cap | Opus 5.6 | Sonnet 5.6 |
| --- | ---: | ---: |
| Numbers used | 10,582 | 10,439 |
| Occurrences of 150 | 29 | 11 |
| Occurrences of 4 | 12 | 32 |
| Consecutive pairs | 10,546 | 10,403 |
| Most frequent absolute step | 169 | 114 |
| Occurrences of that step | 90 | 82 |

The direction reverses between 150 and 4. You can inspect every number in [the distributions](distributions.csv). The detector combines frequency, position and sequence features across the replies. [How matching works](https://aimodeltester.com/docs/matching)

## Can the detector tell these versions apart?

We replayed four groups of previously recorded replies held out of the reference library. Each group contained three replies from a known version. AI Model Tester ranked all 88 candidates. The recorded version came first in all four groups.

| Recorded model | Test group | Opus rank | Sonnet rank |
| --- | ---: | ---: | ---: |
| Opus 5.6 | 1 | **1** | 2 |
| Opus 5.6 | 2 | **1** | 4 |
| Sonnet 5.6 | 1 | 3 | **1** |
| Sonnet 5.6 | 2 | 4 | **1** |

We also scored the first reply and the first two replies from each group. In the first Opus group, Sonnet moved from 13th to second when we added the second reply. Opus stayed first throughout. The [rank table](ranks.csv) contains 12 readings from the same four groups. The [88-candidate evaluation](https://github.com/qikeng2/ai-model-tester/blob/33c1888aaf164b9a0d47f4de119174d8ec7e322a/docs/evaluation.md) covers 176 completed groups across 87 model versions.

## Mixed Opus and Sonnet replies

In Set 2, Opus scored **58.5%** with Sonnet answering the third prompt. When Sonnet answered the second prompt instead, Opus scored **99.6%**. In Set 1, Opus won 46.0% to 37.7% when it supplied only the first reply.

[Replay the experiment](https://aimodeltester.com/models/claude-opus-5-6#mixed-replies) · [Download the 16 combinations](replay.csv)

| Opus replies per group | Opus first | Sonnet first |
| --- | ---: | ---: |
| 3 | 2 | 0 |
| 2 | 6 | 0 |
| 1 | 1 | 5 |
| 0 | 0 | 2 |

We kept each recorded reply with its original prompt and scored all eight combinations in each set. Four reproduce the independent tests and 12 mix their replies. The [December 22 benchmark](../benchmark-2026-12-22.csv) ranked Opus 5.6 first in both of its own tests and in 0 of the 174 other completed tests.

## Recheck the numbers

Run this from the repository root with Python 3. The script uses the standard library and reads the four CSV files in this directory.

```sh
python docs/claude-5-6/verify.py
```

- [lengths.csv](lengths.csv) pairs the requested length with both observed counts for each prompt.
- [distributions.csv](distributions.csv) holds two histograms side by side. The first three columns cover values 1–355. The last three cover absolute steps 0–354. Each reply starts a new sequence.
- [ranks.csv](ranks.csv) records both models’ positions after one, two and three replies. Rank 1 is the closest match.
- [replay.csv](replay.csv) records both ranks and confidence scores for each ordered combination.
- [verify.py](verify.py) checks the paired counts, histograms, recorded ranks and replay outcomes.

## Data and analysis

AI Model Tester paired the prompts, calculated the distributions and replayed the rankings for this study. The reference and evaluation replies come from the December 22 Dubias snapshot. Its reference set contains 36 replies per model collected through OpenRouter’s Anthropic route. The four evaluation groups contain 12 separate replies.

The replay used the AI Model Tester detector with SHA-256 `5c4d26ea355a49dc4833cd3ad6054e5d1007be6bb1c86fc9f498d0ab064d5457`. The tables contain aggregate measurements and ranks. See the [evaluation protocol](https://aimodeltester.com/docs/accuracy) and [reference library notes](https://aimodeltester.com/docs/sources). [Browse model versions](https://aimodeltester.com/models).
