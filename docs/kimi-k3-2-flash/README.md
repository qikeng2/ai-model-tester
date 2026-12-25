# Kimi K3.2 Flash vs. Kimi K3.1 Pro

Kimi Code returned the same model ID, `k3.2-flash`, for both reasoning settings. On 36 matched prompts, Flash returned exactly the requested number of integers once at low effort and 34 times at max effort.

[Explore the interactive Kimi K3.2 Flash fingerprint](https://aimodeltester.com/models/kimi-k3-2-flash)

## Compare reasoning settings

Kimi Code supplied 72 Flash reference replies on December 22, 2026. K3.1 Pro answered the same 36 prompts through OpenRouter on October 24.

| Flash reference replies | Low | Max |
| --- | ---: | ---: |
| Shorter than requested | 9 | 1 |
| Exact length | 1 | 34 |
| Longer than requested | 26 | 1 |
| Repeated picks over equal lengths | 1,443 | 161 |

Filter [replies.csv](replies.csv) to Flash and match the low and max rows by prompt. Compare `returned` with `requested`. The checker capped each reply at its requested length. For the repeat comparison we took the shorter of the two capped lengths, then counted repeats over that many picks from both answers. Sum `common_repeats` for each setting.

In [distributions.csv](distributions.csv), add the low and max columns to reproduce the Flash chart. Flash chose 309 a total of 94 times, including 56 at low effort and 38 at max. The step columns start at zero and measure the absolute difference between consecutive picks. [fingerprints.json](fingerprints.json) contains the chart and replay data, with Flash as the primary model.

## Replay the mixed replies

In [replay.csv](replay.csv), select Set 2 with Pro, Pro, Flash. Flash ranked first at 97.2% and Pro ranked second at 2.7%. Move the Flash reply to the first prompt and Pro takes first place at 71.0%.

[ranks.csv](ranks.csv) tracks the independent rankings after each reply. Both models ranked first in their own two complete groups in the [December 22 benchmark with 89 candidates](../benchmark-2026-12-22-89-models.csv). The independent Flash replies used low effort. The 16 combinations reuse the recorded test replies.

Run `python ../verify-kimi-glm.py` from this directory to check the study files.
