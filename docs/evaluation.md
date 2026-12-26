# Model fingerprint accuracy · December 22, 2026

AI Model Tester ranked the recorded model version first in **166 of 178 completed tests (93.3%)** and in the top three in **174 of 178 (97.8%)**. The recorded version ranked second in eight tests and fell outside the top three in four. Each test used three replies.

[All 180 groups](benchmark-2026-12-22-89-models.csv) · [Top three predictions](evidence-89/predictions.csv) · [Reference counts](evidence-89/reference-counts.csv) · [Verify with Python](#verify-the-figures) · [Data sources and reproducibility](#data-sources-and-reproducibility)

## What was measured?

Each group contains three prompts for a model identified in the API collection records. The detector ranked the same 89 candidates in every test. The 178 completed groups covered 88 versions. Neither of the two Kimi K2.8 Preview groups yielded three usable replies, so that version stayed in the candidate list but contributed no completed tests.

These results measure how often the detector recovered a known label in a fixed regression set. A model missing from the library can still produce a close match. The percentages do not establish which backend served a particular live request.

| Counting rule | Correct first choices | Rate |
| --- | ---: | ---: |
| Completed groups after retries | 166 / 178 | 93.3% |
| All planned groups after retries, including two misses for incomplete groups | 166 / 180 | 92.2% |
| All planned groups using only first attempts | 101 / 180 | 56.1% |

On the first recorded attempt for each prompt, 109 groups had three usable replies. Of those, 101 ranked the recorded version first. The last row divides by all 180 planned groups to capture the effect of incomplete replies.

## How much did the third reply help?

For each completed group we scored the first selected reply, the first two, then all three in prompt order. A selected reply may come from a retry. A rejected sequence counts as a miss.

| Replies | Top 1 | Top 3 | Rejected |
| --- | ---: | ---: | ---: |
| 1 | 143 / 178 (80.3%) | 164 / 178 (92.1%) | 4 |
| 2 | 158 / 178 (88.8%) | 171 / 178 (96.1%) | 3 |
| 3 | 166 / 178 (93.3%) | 174 / 178 (97.8%) | 0 |

Adding the third reply raised the number of correct first choices by eight. The first choice also belonged to the recorded model family in 174 of 178 groups (97.8%). Family accuracy compares family names. Top 3 counts exact version matches anywhere in the first three places.

## Reference library and overlap

The [library inventory](evidence-89/reference-counts.csv) lists 4,285 replies across 89 candidate versions in 17 families. For each candidate, the calibration panel takes one reply for each of 36 numbered queries. Those 3,204 replies form 1,068 triplets. The remaining 1,081 replies contribute to ranking.

The 178 completed tests used **534 separate replies**. We compared each prompt and reply with the corresponding field in all 4,285 reference records. We found **zero identical prompts** and **zero identical replies** across the two sets.

The [overlap file](evidence-89/overlap.csv) records SHA-256 digests of the exact UTF-8 prompt and reply text. Each test row identifies its group and position in prompt order. Reference positions follow library order. The script compares the two sets of prompt digests and the two sets of reply digests separately. This check detects exact duplicates only. Similar wording and variations of the same task can still occur.

## Verify the figures

Download the repository and run this command from its root with Python 3.9 or later. The [script](verify-2026-12-22.py) uses the standard library and runs offline.

```sh
python docs/verify-2026-12-22.py --fingerprint
```

To verify the headline numbers in a spreadsheet, open the [group results](benchmark-2026-12-22-89-models.csv), filter to `complete = 1` and count `rank_3 = 1` for Top 1. For Top 3, count ranks 1 through 3. Divide both counts by 178. The suffix in `rank_3` means three replies.

The [prediction file](evidence-89/predictions.csv) gives the three leading candidates and the first candidate’s confidence for every completed group. Join it to the results by `group`. The verifier checks the recorded rank against these candidates, looks up their families and calculates the calibration error. Using ten equal-width confidence intervals gives **5.33 percentage points** of expected calibration error.

These files let you recount the published rankings and check the overlap calculation. Running the detector again from scratch also requires the original reply texts, scoring code and matching detector binary.

## First-place matches for the four model studies

For each fingerprint, split the 178 completed groups by the recorded model in `expected_model`. Count how often that fingerprint appears in `first_choice` after all three replies.

| Study | First in tests of this model | First in tests of other models |
| --- | ---: | ---: |
| [Claude Sonnet 5.6](claude-sonnet-5-6/README.md) | 2 / 2 | 0 / 176 |
| [Claude Opus 5.6](claude-5-6/README.md) | 2 / 2 | 0 / 176 |
| [GPT-6.3 Astra](gpt-6-3-astra/README.md) | 2 / 2 | 0 / 176 |
| [DeepSeek V4.1 Flash 1214](deepseek-v4-1-flash-1214/README.md) | 2 / 2 | 0 / 176 |

## What changed since December 14?

The [December 14 data](benchmark-2026-12-14.csv) share 166 completed group IDs with this evaluation. On those IDs, first-place matches rose from 152 to 154. Four misses became hits and two hits became misses. All twelve additional completed groups scored correctly. Both the candidate library and the mix of tested versions changed.

## Evaluation records

The 89-candidate run was recorded on December 22 at 07:34 UTC. Its [fixed results snapshot](https://github.com/qikeng2/ai-model-tester/blob/33c1888aaf164b9a0d47f4de119174d8ec7e322a/docs/benchmark-2026-12-22-89-models.csv) matches the [website CSV](https://aimodeltester.com/model-tester/benchmark.csv) used for this report.

| Artifact | Identifier |
| --- | --- |
| Evaluation set | `holdout-1eae36fa-5cae-46c5-ac47-877414c628f0` |
| Calibration run | `20261222T073246793Z-6ac7b1a5` |
| Reference data SHA-256 | `d3d749df723de233549c136d1d7457de48daa812f30bc11455bb82a231a8dba5` |
| Evaluation data SHA-256 | `53106a0141e2722d60ef57b38b3fce067d2c4a93673d319482f82c1888e2762a` |
| Detector binary SHA-256 | `3910a6041914fdcee18b55bbd7e210a1d59164087365d81e934023549a8b0a82` |

Earlier runs have their own reports and denominators. See the [88-candidate evaluation from December 22](https://github.com/qikeng2/ai-model-tester/blob/33c1888aaf164b9a0d47f4de119174d8ec7e322a/docs/evaluation.md) and the [83-candidate evaluation from December 14](https://github.com/qikeng2/ai-model-tester/blob/96c04d22012af36e1431bdd779c738892972b3ed/docs/evaluation.md).

## Data sources and reproducibility

### Reference library

The December 22, 2026 [detector binary](https://aimodeltester.com/model-tester/shared_detector.bin) includes calibration run `20261222T073246793Z-6ac7b1a5`. Check its SHA-256 against the [evaluation records](#evaluation-records) before using a current download.

A prompt **environment** specifies the system instructions and the text preceding the task. Each of 12 environments has three standard prompts. Reference prompts request 218–333 integers. Test prompts request 292–332 integers.

Counting one reply per candidate for each of the 36 standard prompts gives **3,204 replies** (89 × 12 × 3). Of the 89 candidates, 75 have exactly 36 replies each. The other 14 contribute **1,081 additional replies**, bringing the training total to **4,285**.

### Additional reference replies

The [reference counts CSV](evidence-89/reference-counts.csv) lists each candidate separately. The table groups the four Gemini 4 variants because each contributes the same number of additional replies.

| Candidate | Additional replies |
| --- | --- |
| Gemini 4 Carbon, Argon, Hydrogen and Neon | **432** across four variants. Each ran all 36 prompts on three routes via OpenRouter (Google AI Studio, Vertex AI US and Vertex AI global). |
| Claude Sonnet 5 | **36** from a second run via OpenRouter’s Anthropic route. |
| Claude Opus 5 | **58** from 17 repeated queries and 8 probes via Mono, plus 33 revised queries via OpenRouter’s Anthropic route. |
| Claude Fable 5.1 | **13** from 2 repeated queries and 11 probes via Mono. |
| Claude Fable 5 | **2** from repeated queries via Mono. |
| GPT-6 Astra | **180** additional replies for the pooled GPT-6 Astra and GPT-6.1 Sol entry. |
| GPT-6.2 Sol, GPT-6.2 Astra and GPT-6.3 Astra | **216** across three entries, with 72 additional replies each. |
| Gemini Helium | **108** additional replies across three further collections. |
| Kimi K3.2 Flash | **36** additional replies at max effort on Kimi Code, paired with 36 low-effort replies. |

#### Training and calibration

The **production ranker** trains on all 4,285 replies. The **calibration panel** takes the first record in file order for each candidate and each query ID from `query-01` through `query-36`. Grouping those 3,204 replies by candidate and environment gives 1,068 triplets. Each triplet contributes one prediction to the [calibration fit](https://aimodeltester.com/docs/technical-details#parameter-estimation).

The additional replies affect calibration through ranker training. They contribute no extra triplets.

- **1,062 additional numbered replies** follow the environment of their query. Each calibration fold excludes every training reply from the held-out environment, including repeats and prompt variants.
- **19 separate probes** have the condition `holdout-clean` and no numbered environment. They remain in the training data for every fold. These records belong to the reference library and are separate from the [evaluation groups](#evaluation-groups).

### Distribution samples

The [distribution charts](https://aimodeltester.com/docs/detection#number-preferences) pool 36 replies for each of the three models below. For each reply, keep the first requested number of valid picks, or all available picks if fewer. Divide each count by that model’s total. Group the same counts by their last digit for the second chart.

| Model | Reference ID | Numbers |
| --- | --- | ---: |
| Gemini 3.8 Flash | `gemini-3.8-flash` | 10,582 |
| Claude Haiku 4.5 | `claude-haiku-4.5` | 9,787 |
| DeepSeek V4.1 Flash | `deepseek-v4.1-flash` | 10,584 |

The order experiment uses the first 241 values from Claude Haiku 4.5, batch `migration-362ecb2748d8fd93bb5e8faf`, query 08. The shuffle and uniform draws use a fixed seed so that reloading preserves the comparison.

The [fingerprint comparison CSV](evidence-89/fingerprint-comparison.csv) contains one row per reply. To reproduce the [three-model comparison](https://aimodeltester.com/docs/principles#why-random-numbers-reveal-a-fingerprint), divide the sum of `n267` by the sum of `values` for each model. Divide the sum of `small_steps` by the sum of `values − 1` to count adjacent pairs within replies. A step of exactly 20 qualifies.

#### Repeatability protocol

The same CSV includes 288 Gemini 4 replies from November 2026. Each variant answered the same 36 prompts twice using Chat Completions with low reasoning effort. Carbon and Argon used the Vertex AI US route through OpenRouter. Hydrogen and Neon used the global route. The interval between runs varied by model.

1. For each model and run, sum columns `n1` through `n355` separately over the 36 replies. Divide each count by the total number of values in that run to get a frequency distribution.
2. Compare run 1 with run 2 of the same model and with run 2 of its partner. For distributions `p` and `q`, compute total variation distance as `½ × Σᵥ |p(v) − q(v)|` over all 355 values.
3. Repeat the calculation within each environment. Group queries 01–03 together, then 04–06, and continue through 34–36. Compare distances before rounding to obtain the [48 paired results](https://aimodeltester.com/docs/principles#repeatability).

### Evaluation groups

The [example sequences](https://aimodeltester.com/model-tester/fingerprint-example.json) come from group 1 of the `gemini-3.8-flash` evaluation set in prompt order, from revision `fec1f13a4a747eddbe6b787dd07d4d70a6eb5c08`. These replies are excluded from calibration.

The missing-model case uses group 2 of `openpangu-2.0-pro`. This evaluation uses the complete in-library groups from `holdout-1eae36fa-5cae-46c5-ac47-877414c628f0`. The overlap check found no identical prompts or reply texts shared with the reference set.

The evaluation uses the accepted attempt recorded for each prompt. It scores the first reply, the first two replies and all three replies in prompt order. Each run ranks all 89 candidates using the same [frequency and position scores](https://aimodeltester.com/docs/matching) and [calibration procedure](https://aimodeltester.com/docs/technical-details#ranking-math). A rejected sequence counts as a miss.

### Evaluation file format

The [evaluation CSV](benchmark-2026-12-22-89-models.csv) contains one row for each of the 180 planned groups. The [verification script](verify-2026-12-22.py) reads this file directly.

| Column | Meaning |
| --- | --- |
| `group` | Unique evaluation group identifier. |
| `expected_model` | Model version recorded for the test. |
| `complete` | 1 if all three prompts have an accepted reply after retries, otherwise 0. |
| `rank_1`, `rank_2`, `rank_3` | Rank of the recorded model using the first one, two or three selected replies. A rank of 1 is a correct first choice. A rejected sequence has the value `rejected`. Incomplete groups have empty ranks. |
| `first_choice` | Highest-ranked model using all three selected replies. |
| `first_pass_usable` | Number of usable replies on the first recorded attempt per prompt. |
| `first_pass_rank` | Rank of the recorded model using first attempts only. Empty if no ranking was produced. |
