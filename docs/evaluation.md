# Model fingerprint accuracy · December 22, 2026

AI Model Tester ranked the recorded version first in **164 of 176 completed tests (93.2%)** and in the top three in **173 of 176 (98.3%)**. Nine targets ranked second and three ranked below third. The top choice belonged to the recorded model family in 172 of 176 tests (97.7%).

[Inspect all 178 groups](benchmark-2026-12-22.csv) · [Check the calculations](verify-2026-12-22.py) · [December 14 report](https://github.com/qikeng2/ai-model-tester/blob/96c04d22012af36e1431bdd779c738892972b3ed/docs/evaluation.md)

## What was measured?

We replayed the [Dubias evaluation set](https://github.com/Ikaleio/dubias/blob/0acc4f08693ec4d8b522166727c771858f184a26/holdout/report/latest.json) with its matching detector. The labels come from API collection records. The reference library contained 88 candidate versions across 17 families and 4,213 reference replies. Confidence calibration used 1,056 groups across 12 prompt settings. The evaluation used separate replies. The overlap check found no identical prompts or reply texts shared with the reference set.

Each planned test used three prompts. For retried prompts, the replay uses the accepted attempt selected in the source report. Two Kimi K2.8 Preview groups remained incomplete, leaving 176 complete groups covering 87 target versions. These results describe a fixed test with known candidates. Performance can differ when a provider serves an unlisted model.

| Counting rule | Correct first choices | Rate |
| --- | ---: | ---: |
| Completed groups after retries | 164 / 176 | 93.2% |
| All planned groups after retries, counting incomplete groups as misses | 164 / 178 | 92.1% |
| All planned groups on the first attempt, requiring three usable replies | 100 / 178 | 56.2% |

On first attempts, 108 groups supplied three usable replies. The last row measures how often this collection produced a complete, correct result without retries.

## First-place matches for the four model studies

For each fingerprint, split the 176 completed groups by the recorded model in `expected_model`. Count how often that fingerprint appears in `first_choice` after all three replies. Each row uses the same benchmark. Mixed replays and shortened replies are separate experiments.

| Study | First in tests of this model | First in tests of other models |
| --- | ---: | ---: |
| [Claude Sonnet 5.6](claude-sonnet-5-6/README.md) | 2 / 2 | 0 / 174 |
| [Claude Opus 5.6](claude-5-6/README.md) | 2 / 2 | 0 / 174 |
| [GPT-6.3 Astra](gpt-6-3-astra/README.md) | 2 / 2 | 0 / 174 |
| [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214/README.md) | 2 / 2 | 0 / 174 |

## How much did the third reply help?

We scored each completed group in recorded prompt order against the same 88 candidates. The one-reply test uses the first selected reply, even if collecting it took a retry. A rejected sequence counts as a miss.

| Replies | Top 1 | Top 3 | Rejected |
| --- | ---: | ---: | ---: |
| 1 | 141 / 176 (80.1%) | 162 / 176 (92.0%) | 4 |
| 2 | 156 / 176 (88.6%) | 169 / 176 (96.0%) | 3 |
| 3 | 164 / 176 (93.2%) | 173 / 176 (98.3%) | 0 |

The third reply increased the number of correct first choices by eight. Top 1 requires an exact version match. Top 3 includes ranks 1, 2 and 3. A family match allows different versions within the same family.

## What changed since December 14?

The [earlier CSV](benchmark-2026-12-14.csv) has 166 completed group IDs in common with this run. On those IDs, first-place matches rose from 152 to 154. Four misses became hits and two hits became misses. All ten additional completed groups scored correctly. The change in the overall rate reflects both the detector update and the mix of targets.

## Verify the figures

Run `python docs/verify-2026-12-22.py` from the repository root to recount the two benchmarks. To check the fingerprint results in a spreadsheet, filter the [CSV](benchmark-2026-12-22.csv) to `complete = 1` and count `rank_3_replies = 1` for Top 1. Count ranks 1 through 3 for Top 3.

The rank columns give the position of the recorded target after each additional reply. Empty ranks indicate incomplete groups. A value of `rejected` marks a failed sequence check. The choice columns show the three final predictions in order. The `family_match` column records whether the first prediction belongs to the target family. The first-pass columns track usable replies and target rank before retries.

## Evaluation records

The [versioned evaluation report](https://github.com/Ikaleio/dubias/blob/0acc4f08693ec4d8b522166727c771858f184a26/holdout/report/latest.json) records the selected attempts, the first-attempt results and the full three-reply rankings. Match each CSV `group` to the report’s `groups[].id`. The one- and two-reply columns come from replaying the corresponding prefixes with partial scoring enabled.

| Artifact | Identifier |
| --- | --- |
| Snapshot | `0acc4f08693ec4d8b522166727c771858f184a26` |
| Evaluation set | `holdout-1eae36fa-5cae-46c5-ac47-877414c628f0` |
| Reference data SHA-256 | `b956e72162d88ddf9269ddbc813dca60b136649b5c1d4ffb3942264d72fe7f63` |
| Detector binary SHA-256 | `5c4d26ea355a49dc4833cd3ad6054e5d1007be6bb1c86fc9f498d0ab064d5457` |

The [hosted detector file](https://aimodeltester.com/model-tester/shared_detector.bin) matched the detector SHA-256 above on December 22, 2026. That URL follows the live deployment. To check which version you downloaded, save it as `shared_detector.bin` and run the following command.

```sh
python -c "import hashlib, pathlib; print(hashlib.sha256(pathlib.Path('shared_detector.bin').read_bytes()).hexdigest())"
```

For a full replay, use `holdout/samples.jsonl` and `data/shared_detector.bin` at the snapshot above. For each complete group, match each sample ID and selected attempt, preserve prompt order and score the first one, first two and all three with `analyzeSharedOutputs` in `shared/shared-detector.ts`. Compare each three-reply ranking with the report’s `result.truth_rank` and `result.top3`. The CSV contains model IDs and outcomes only. See [Dubias licensing and attribution](https://github.com/Ikaleio/dubias/blob/0acc4f08693ec4d8b522166727c771858f184a26/LICENSE).
