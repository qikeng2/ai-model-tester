# MiniMax M4 vs. MiniMax M3.1 Flash

MiniMax M4 began 10 of 36 replies with 17. Every one of those replies continued with 304 and 88. M3.1 Flash opened twice with 17 and followed it with a different number each time.

[Explore the interactive fingerprint comparison](https://aimodeltester.com/models/minimax-m4)

## Reference replies

Both models answered the same 36 prompts through MiniMax on OpenRouter. M4 used low reasoning effort. The reference library dates are December 4, 2026 for M4 and October 25, 2026 for Flash.

| Measurement | M4 | M3.1 Flash |
| --- | ---: | ---: |
| Replies containing 352 | 36 | 11 |
| Replies starting with 17, 304, 88 | 10 | 0 |
| Replies of the requested length | 28 | 15 |
| Numbers analyzed | 10,580 | 10,513 |
| Repeated picks within replies | 719 | 2,270 |

In [replies.csv](replies.csv), match rows by prompt. We kept up to the number of picks requested in each prompt. Each occurrence after the first occurrence of a value in the same reply counts as a repeat. Gaps are absolute differences between consecutive picks within one reply.

[fingerprints.json](fingerprints.json) contains the chart data. The frequency and opening arrays start at number 1. The step array starts at gap 0. The primary model is M4.

## Independent tests and mixed replies

Both models ranked first in both of their independent three-reply tests in the [December 22 evaluation with 89 candidates](../benchmark-2026-12-22-89-models.csv). The [test reply measurements](holdout.csv) include the attempt number of each accepted answer. Flash needed a second attempt on the second prompt in Set 1.

We selected one recorded answer per prompt in the original order. Each set gives eight combinations. Compare [the original rankings](replay.csv) with [the rankings after removing each first pick](without-first.csv). We applied the length cutoff before dropping the opening number.

Set 1 with M4, Flash, Flash ranked Mistral 5 Nano first at 46.5%. Changing only the second reply to M4 put M4 first at 99.9%. Both answers to that prompt contained 303 picks. M4 had two gaps of 20 or less and Flash had 272.

Run `python verify.py` from this directory to check the counts, match the independent results to the benchmark and compare all 32 replay states with the chart data.

## Measurements by prompt

### How we counted picks

The 36 prompts requested 10,584 numbers in total. For each row in [replies.csv](replies.csv), take the smaller of `requested` and `returned`. Sum those values to reproduce the number of picks analyzed. Each reply contributes one fewer adjacent pair than its number of picks.

| Count | M4 | M3.1 Flash |
| --- | ---: | ---: |
| Returned | 10,594 | 13,626 |
| Above the requested count | 14 | 3,113 |
| Missing from short replies | 4 | 71 |
| Analyzed | 10,580 | 10,513 |
| Adjacent pairs | 10,544 | 10,477 |
| Gaps of 21 to 50 | 145 | 290 |
| Multiples of ten | 881 | 743 |

M4 went over by 14 picks across four replies and fell short by one in four others. Prompt 27 accounts for 67 of Flash’s 71 missing picks. It returned 265 of the requested 332.

### Where the first repeat occurred

Prompt 18 was the only matched prompt where the two models started with the same number. M4 followed 47 with 312 and Flash followed it with 193. After the cutoff, the two replies had the same length.

| Prompt 18 | M4 | M3.1 Flash |
| --- | ---: | ---: |
| Returned | 327 | 328 |
| Analyzed | 327 | 327 |
| First repeat at position | 310 | 131 |
| Repeated picks | 1 | 68 |

M4 opened prompts 5, 9 and 28 with 17, 304, 88. It made no repeats on prompts 5 and 28 and 36 repeats on prompt 9. Check the first three columns of picks alongside `repeats`. For 352, count rows with a positive `count_352` for reply coverage and sum that column for total occurrences.

### How to reproduce a mixed result

In [holdout.csv](holdout.csv), choose a group and a model for each of the three reply positions. Find those three IDs in order in [replay.csv](replay.csv) and [without-first.csv](without-first.csv). The first-choice columns identify the winning model and its score, even when both MiniMax models ranked lower. The second prompt of Set 1 used Flash’s second attempt. Its first stopped after 144 numbers.
