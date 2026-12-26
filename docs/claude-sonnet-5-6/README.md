# Claude Sonnet 5.6 vs. Sonnet 5.5

Sonnet 5.6 picked 217 a total of 36 times. **32 of those picks opened a reply.** Sonnet 5.5 used 217 almost as often, 31 times, but only three times at the start. Both versions opened with 217 on prompts 6, 14 and 35.

[Replay the experiment](https://aimodeltester.com/models/claude-sonnet-5-6#mixed-replies) · [Reference counts](prompts.csv) · [Chart data](distributions.csv) · [Independent rankings](ranks.csv)

## Where the numbers appeared

Dubias collected the replies from Anthropic through OpenRouter on September 28, 2026 for Sonnet 5.5 and December 22, 2026 for Sonnet 5.6. AI Model Tester paired the 36 prompts by ID, text, system instructions and requested count. The detector kept up to the requested number of picks from each reply.

| Measure | Sonnet 5.6 | Sonnet 5.5 |
| --- | ---: | ---: |
| Replies at the requested length | 18 / 36 | 34 / 36 |
| Numbers returned | 10,477 | 10,597 |
| Numbers analyzed | 10,439 | 10,582 |
| 217 in first position | 32 | 3 |
| 217 in later positions | 4 | 28 |
| 187 in first position | 0 | 19 |
| 187 in later positions | 36 | 23 |
| Adjacent gaps of 20 or less | 0 / 10,403 | 2 / 10,546 |

[prompts.csv](prompts.csv) has one row per prompt and version. Subtract `starts_217` from `count_217` to count later occurrences. [distributions.csv](distributions.csv) gives frequencies and opening counts for numbers 1–355 alongside absolute step sizes 0–354. Each reply starts a new sequence.

## What changed when we removed the first number?

In Set 2, Sonnet 5.5 supplied the middle reply and Sonnet 5.6 supplied the other two. Sonnet 5.6 ranked first with **99.7%** confidence.

In Set 1, the biggest drop among combinations with two Sonnet 5.6 replies came when Sonnet 5.5 answered first. Removing three numbers from the 916 analyzed picks lowered Sonnet 5.6 confidence by **11.9 percentage points**. With three Sonnet 5.6 replies, the drop was 0.1 point.

| Set 1, in prompt order | Original | First picks removed |
| --- | ---: | ---: |
| 5.5 / 5.6 / 5.6 | 77.6% | 65.7% |
| 5.6 / 5.5 / 5.6 | 92.1% | 89.4% |
| 5.6 / 5.6 / 5.5 | 74.4% | 67.7% |
| 5.6 / 5.6 / 5.6 | 97.2% | 97.1% |

Join [replay.csv](replay.csv) and [without-first.csv](without-first.csv) by `group`, `reply_1`, `reply_2` and `reply_3`. Each set has eight combinations. We applied the length cap before dropping the opening picks, so each shortened run uses exactly three fewer numbers. All 16 combinations kept the same winner.

## Independent rankings

The replays use 12 held-out replies from four independent tests. [ranks.csv](ranks.csv) records the first two candidates and both Sonnet ranks after one, two and three replies. Claude Fable 5.2 placed second in both complete Sonnet 5.6 tests. Sonnet 5.5 placed ninth and tenth.

In the [December 22 benchmark](../benchmark-2026-12-22.csv), Sonnet 5.6 ranked first in both tests labeled Sonnet 5.6 and in 0 of the 174 other completed tests.

## Verify the results

Run [verify.py](verify.py) from the repository root with Python 3. It checks the five CSVs against each other and the published benchmark using the standard library.

```sh
python docs/claude-sonnet-5-6/verify.py
```

[Evaluation records, Dubias source snapshot and detector checksum](https://github.com/qikeng2/ai-model-tester/blob/33c1888aaf164b9a0d47f4de119174d8ec7e322a/docs/evaluation.md#evaluation-records)
