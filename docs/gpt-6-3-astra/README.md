# GPT-6.3 Astra vs. GPT-6.2 Astra

Across 36 prompts at low reasoning effort, GPT-6.3 Astra produced **one pair of consecutive numbers with a gap of 20 or less**. At max effort, it produced 319. GPT-6.2 Astra produced more of these short steps at each of the three settings.

| Reasoning effort | GPT-6.3 Astra | GPT-6.2 Astra |
| --- | ---: | ---: |
| low | 1 / 10,545 | 57 / 10,536 |
| xhigh | 180 / 10,546 | 361 / 10,547 |
| max | 319 / 10,548 | 473 / 10,547 |
| All settings | 500 / 31,639 (1.58%) | 891 / 31,630 (2.82%) |

## Reference replies

Dubias collected 108 replies per version through OpenAI on OpenRouter. Both versions answered the same 36 prompts at each setting. The low runs took place on November 17, 2026 for GPT-6.2 and December 11 for GPT-6.3. Both xhigh and max runs took place on December 17.

[replies.csv](replies.csv) pairs answers by prompt and effort. Each prompt requested 218–333 integers from 1 to 355. Take the smaller of the requested and returned counts, then subtract one to get the number of consecutive pairs. Count the absolute differences within each reply, including zero for repeated neighbors. [distributions.csv](distributions.csv) gives counts for all 355 numbers and all steps from 0 to 354.

## How often did max produce more short steps?

Match the xhigh and max rows in [replies.csv](replies.csv) by prompt number and compare each version’s count of gaps from 0 through 20.

| Version | More at max | More at xhigh | Equal counts |
| --- | ---: | ---: | ---: |
| GPT-6.3 Astra | 19 | 6 | 11 |
| GPT-6.2 Astra | 24 | 9 | 3 |

On [prompt 26](https://aimodeltester.com/models/gpt-6-3-astra#effort), GPT-6.3 produced 24 short steps at xhigh and GPT-6.2 produced seven. At max they tied at 15. All four replies contained 317 numbers.

## Independent tests and mixed replies

Each version ranked first in both of its independent three-reply tests against 87 other candidates. The 12 replies came from separate low-effort runs held out of the reference data. [ranks.csv](ranks.csv) tracks each group after one, two and three replies. The [December 22 evaluation](../benchmark-2026-12-22.csv) includes the final rankings.

[replay.csv](replay.csv) uses the same 12 replies. Each of the two prompt sets has eight combinations, with each answer kept in its original slot. Four combinations reproduce the original tests. In all 12 mixed combinations the version supplying two replies ranked first. In set 2, GPT-6.3 scored 55.4% when GPT-6.2 supplied the third reply and 91.2% when it supplied the first. These replays add no independent tests.

In the December 22 benchmark, GPT-6.3 Astra ranked first in both of its own tests and in 0 of the 174 other completed tests.

## Verify the tables

Run [verify.py](verify.py) from the repository root with Python 3. It checks the counts, histogram totals, combinations and recorded ranks using only the standard library.

```sh
python docs/gpt-6-3-astra/verify.py
```

AI Model Tester used detector SHA-256 `5c4d26ea355a49dc4833cd3ad6054e5d1007be6bb1c86fc9f498d0ab064d5457` for the rankings.

[Check chat replies](https://aimodeltester.com/) · [Test an API endpoint](https://aimodeltester.com/api-key-tester) · [Model Database](https://aimodeltester.com/models)
