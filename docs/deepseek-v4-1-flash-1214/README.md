# DeepSeek V4.1 Flash 1214 vs. Flash 1017

On December 14, 2026, all 36 reference replies from DeepSeek through OpenRouter carried a model ID ending in `1017`. On the same 36 prompts, the December replies contained **79.1% fewer repeated picks** than the October replies. Both samples matched the requested length on every prompt.

[Explore the interactive comparison](https://aimodeltester.com/models/deepseek-v4-1-flash-1214#repeat-positions) · [Reference data](prompts.csv) · [Independent rankings](rankings.csv) · [Verification script](verify.py)

## How the samples got their labels

| Collection date | Dubias fingerprint | OpenRouter model ID in both the request and response |
| --- | --- | --- |
| October 17, 2026 | Flash 1017 | `deepseek/deepseek-v4.1-flash` |
| December 14, 2026 | Flash 1214 | `deepseek/deepseek-v4.1-flash-1017` |

[DeepSeek announced the 1214 update](https://api-docs.deepseek.com/updates/#deepseek-v41-flash-1214-update) for its official API on December 14. [Dubias recorded the December sample](https://github.com/Ikaleio/dubias/blob/0acc4f08693ec4d8b522166727c771858f184a26/docs/content/docs/reference/data.en.mdx#L144-L149) under 1214 based on that announcement and the collection route. The requests pinned DeepSeek as the provider on OpenRouter and disabled fallback. The provider’s `system_fingerprint` also changed between the two collections.

In both CSVs, `bank_id` identifies the sample in the fingerprint library and `response_model` preserves the model ID returned by OpenRouter. The ranking file also records the requested ID.

## Repeat positions

[prompts.csv](prompts.csv) contains 72 rows. Pair the two rows with the same `prompt` number. A repeat is any pick already seen in that reply. The positions in `repeat_positions` start at one. An empty field means every pick was distinct.

| Across 36 replies | Flash 1214 | Flash 1017 |
| --- | ---: | ---: |
| Total picks | 10,584 | 10,584 |
| Replies without repeats | 22 | 4 |
| Repeated picks | 131 | 627 |
| Share of picks repeated | 1.24% | 5.92% |
| Median repeats per reply | 0 | 5 |
| Repeats in positions 1–100 | 0 | 7 |
| Repeats in positions 101–200 | 10 | 99 |
| Repeats after position 200 | 121 | 521 |

The difference grew late in the replies. Positions after 200 accounted for **400 of the 496 fewer repeats** in December. On prompt 20, Flash 1214 used 310 distinct numbers and Flash 1017 repeated 67 picks. Prompt 36 reversed the result, with 33 repeats for Flash 1214 and none for Flash 1017.

## Independent tests

[rankings.csv](rankings.csv) follows four groups of three held-out replies, two per fingerprint. Each group has three rows showing the ranking after one, two and three replies. In December group 2, Flash 1017 led after one reply. Flash 1214 moved from third to first after the second and stayed first after the third.

In the [December 22 benchmark](../benchmark-2026-12-22.csv), Flash 1214 ranked first in **2 of 2** completed groups labeled Flash 1214 and **0 of 174** completed groups with other labels. These counts use `complete = 1` and the final `first_choice` for each group. Two incomplete groups are excluded.

## Reproduce the results

Run the following command from the repository root with Python 3. The script uses the standard library to check the paired rows, repeat counts, successive ranks and benchmark totals.

```sh
python docs/deepseek-v4-1-flash-1214/verify.py
```

To recalculate the positions directly from the original replies, pass the path to [unified_reference.jsonl from the Dubias snapshot](https://github.com/Ikaleio/dubias/blob/0acc4f08693ec4d8b522166727c771858f184a26/data/unified_reference.jsonl). The script checks the snapshot checksum, prompt pairs, request IDs, response IDs and every reference row.

```sh
python docs/deepseek-v4-1-flash-1214/verify.py /path/to/unified_reference.jsonl
```

[Evaluation records and detector version](https://github.com/qikeng2/ai-model-tester/blob/33c1888aaf164b9a0d47f4de119174d8ec7e322a/docs/evaluation.md#evaluation-records) · [Dubias license](https://github.com/Ikaleio/dubias/blob/0acc4f08693ec4d8b522166727c771858f184a26/LICENSE)
