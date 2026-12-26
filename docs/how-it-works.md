# How AI Model Tester works

AI Model Tester estimates which known AI model best matches the replies from a chatbot or API.

## From replies to a fingerprint

Each prompt asks a model to pick roughly 300 integers from 1 to 355. Models tend to favor particular numbers and produce different patterns in how those numbers appear. AI Model Tester turns those patterns into features and compares them with reference replies from known model versions.

The scoring looks at three kinds of evidence:

| Feature | What it measures |
| --- | --- |
| Frequency | Which numbers appear and how often, using a histogram across the 1 to 355 range. |
| Position | Where values and last digits tend to appear within a reply. |
| Order and sequence | Step sizes, repeated values, correlations at several lags, and transitions between value ranges or last digits. |

Two replies can contain the same numbers in a different order and still produce different fingerprints. That is why the test asks you to paste the model's reply as written, without sorting or rearranging it.

## How candidates are ranked

The detector standardizes and combines the frequency score with the position-and-order score, then ranks the known model versions in the reference bank.

- One or two usable replies can produce an early ranking.
- With three usable replies and matching calibration, the detector also shows **relative confidence**. Each percentage shows how strongly the replies favor that candidate in the reference library.

Before ranking, the detector checks whether the sequence looks like a model's own choices. A random-number program, a sorted list, or a rearranged sequence can fail these checks even when it has enough numbers.

## Reference library

The reference library contains replies from known model versions to the standardized prompts. Each enrolled version can have multiple reference replies, capturing patterns that recur across runs and variation within the same model.

The [December 22, 2026 benchmark](evaluation.md) used **4,285 reference replies from 89 model versions across 17 families**. See the [Sample Library](https://aimodeltester.com/models) for the current list.

## Detection accuracy

On the same 178 completed test groups, the detector ranked the recorded version first in **143 tests with one reply**, **158 with two** and **166 with three**. The last figure gives a Top-1 accuracy of **93.3%**. The correct model appeared among the first three candidates in **174 tests (97.8%)**.

The [benchmark report](evaluation.md) separates completed tests, retries and first attempts. The [group results](benchmark-2026-12-22-89-models.csv) include all 180 planned tests.

## Provenance and credits

AI Model Tester builds on open work in model fingerprinting:

- [Dubias](https://github.com/Ikaleio/dubias) provides scoring code and reference-material ideas. The project was formerly known as LM Fingerpoint Detector and LM Fingerprint Detector.
- [ModelTrace](https://github.com/xqy2006/ModelTrace) contributed algorithm ideas and original data used upstream.
- [HLWY AI Checker](https://github.com/hanlinwenyuan/hlwy-ai-checker) inspired comparing number-choice patterns from official and third-party APIs.

See the official [Overview](https://aimodeltester.com/docs) and [Sample Library](https://aimodeltester.com/models) for current details.
