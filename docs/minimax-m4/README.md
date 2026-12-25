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
