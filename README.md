# AI Model Tester

**Find out which AI model you're actually using.**

[AI Model Tester](https://aimodeltester.com/) is a free web app that estimates which model is behind a chatbot, API reseller, aggregator, or app. It compares replies to short integer prompts with fingerprints from known models, then ranks the closest matches.

**Website: [aimodeltester.com](https://aimodeltester.com/)**

Free to use. No login required. The chat-reply detector needs no API key.

## What it helps you check

- **Is an API reseller or gateway watering down the service?** Test whether a third-party relay or gateway is actually serving the model it advertises.
- **What does an aggregator API really deliver?** Estimate which model is answering requests behind a shared API.
- **Which model is an app hiding?** Uncover the likely underlying model in wrappers and apps that hide or rename model names.
- **Did a provider silently switch models?** Keep a baseline and rerun the test after an update.
- **Are two chat products using the same model?** Compare their rankings against the same reference library.

## Highlights

- [Harder chess puzzles and all 57 reference positions](docs/ai-intelligence-test/v6/README.md). GPT-6.3 Astra High solved 5 of 16 Level 4 puzzles in two fresh Codex sessions. The study includes eight fixed prompts and a scoring script for comparing new models.
- [96 new chess positions tested in local Codex](docs/ai-intelligence-test/challenge-bank/README.md). GPT-6.3 Astra High scored 8/8 on two of 16 mixed sheets. [Filter the candidates](docs/ai-intelligence-test/challenge-bank/bank.csv) or download the [offline picker](docs/ai-intelligence-test/challenge-bank/picker.html).
- [Eight chess puzzles in one reply](docs/ai-intelligence-test/README.md). GPT-6.3 Astra solved 36 of 37 positions on High and 23 on Low in Codex. Check the five prompts, final replies, DeepSeek Harness runs and scoring script.
- [GLM-5.4 vs. Claude Fable 5.2](docs/glm-5-4/README.md). Removing 217 from three mixed replies changed the leading match in one of 16 combinations.
- [Kimi K3.2 Flash vs. K3.1 Pro](docs/kimi-k3-2-flash/README.md). Flash returned the requested count on 34 of 36 prompts at max reasoning effort and one at low.
- [MiniMax M4 vs. M3.1 Flash](docs/minimax-m4/README.md). Every M4 reference reply included 352. Replay the mix of three MiniMax replies that ranked Mistral 5 Nano first.
- [Claude Sonnet 5.6 vs. 5.5](docs/claude-sonnet-5-6/README.md). Sonnet 5.6 opened 32 of 36 lists with 217. Compare 16 reply combinations before and after removing each opening number.
- [DeepSeek V4.1 Flash 1214 vs. 1017](docs/deepseek-v4-1-flash-1214/README.md). Repeated picks fell from 627 to 131 across 36 matched prompts. Explore the response IDs, repeat positions and independent rankings.
- [GPT-6.3 Astra fingerprint study](docs/gpt-6-3-astra/README.md). Compare three reasoning settings across 108 replies per version and inspect the results of 16 reply combinations.
- [Claude Opus 5.6 fingerprint analysis](https://aimodeltester.com/models/claude-opus-5-6). Compare Opus and Sonnet on 36 identical prompts and explore how the top match changes across 16 combinations of replies.
- **93.3% Top-1 and 97.8% Top-3 accuracy** on [178 completed three-reply tests](#detection-accuracy) covering 88 model versions. [Check every result](docs/benchmark-2026-12-22-89-models.csv).
- **Free, no login, no API key needed** for the chat-reply detector. Copy the prompts, send them in a fresh chat, and paste the replies.
- **Three replies are enough** for a full test. One or two replies can produce a partial ranking with **Force detection**.
- **Behavioral fingerprints.** The detector compares how often each number appears, where it appears and which numbers follow it.
- **Chat tests run in your browser.** The browser downloads the reference data and scores your replies locally. Reloading the tab clears the replies.
- **API testing** uses the site proxy to collect replies. Your browser scores them locally.

## Tools

| Tool | What it does | Link |
| --- | --- | --- |
| Model fingerprint detector | Compare chat replies with known model fingerprints | [Open detector](https://aimodeltester.com/) |
| AI Intelligence Test | Score eight chess puzzles and compare recorded moves | [Take the chess test](https://aimodeltester.com/ai-intelligence-test) |
| AI content detector | Check Chinese and English text for AI writing patterns | [Open content detector](https://aimodeltester.com/ai-content-detector) |
| API endpoint tester | Collect replies from an endpoint and rank the closest model match | [Open API tester](https://aimodeltester.com/api-key-tester) |
| API connection check | Check an API key and list the models an endpoint reports | [Open API check](https://aimodeltester.com/api-key-check) |
| API Playground | Send messages and compare model responses | [Open Playground](https://aimodeltester.com/api-playground) |
| Sample Library | See which model versions are in the reference bank | [Browse library](https://aimodeltester.com/models) |

## Quick start

### Test a chat app or chatbot

1. Open the [detector](https://aimodeltester.com/).
2. Copy one prompt from each of the three cards. Send each prompt in a separate fresh chat with the same model.
3. Wait for the full reply, then paste it into the card that supplied the prompt. Keep the numbers in the original order.
4. Select **Detect**. The ranking shows the closest matching model versions in the reference library.

With one or two complete replies, select **Force detection** for an early ranking.

### Test an API endpoint

1. Open the [API tester](https://aimodeltester.com/api-key-tester).
2. Enter your endpoint URL, API key, and model ID or deployment alias.
3. Select **Check model fingerprint**. The tester sends three generation requests and scores the replies when they arrive.

## How it works

Each test prompt asks a model to choose roughly 300 integers from 1 to 355. Different models tend to prefer different numbers and produce different patterns in their sequences. AI Model Tester extracts features from those replies:

- **Frequency**: which numbers a model chooses and how often.
- **Position**: where values tend to appear within a reply.
- **Order and sequence**: step sizes, repeats, correlations, and transitions.

The detector compares those features with reference replies from known model versions and ranks the closest matches. With three usable replies and compatible calibration, it can also show relative confidence among the candidates in the current reference bank.

The reference library contained **89 model versions across 17 families and 4,285 reference replies** on December 22, 2026. See the [Sample Library](https://aimodeltester.com/models) for the live list.

## Detection accuracy

In the December 22, 2026 benchmark, the detector ranked the recorded model version first in **166 of 178 completed tests (93.3%)**. It placed that version in the first three in **174 of 178 (97.8%)**.

We replayed the same 178 groups with one, two and three accepted replies. Each test compared 89 candidates. A rejected sequence counted as a miss.

| Replies used | Correct first choice (Top 1) | Correct within first three (Top 3) |
| --- | ---: | ---: |
| First | 143/178 (80.3%) | 164/178 (92.1%) |
| First two | 158/178 (88.8%) | 171/178 (96.1%) |
| All three | 166/178 (93.3%) | 174/178 (97.8%) |

The benchmark allowed retries. Two of the 180 planned groups never produced three usable replies. Including both as misses gives **166/180 (92.2%)** for Top 1. On first attempts alone, 109 groups had three usable replies and 101 of the 180 planned groups returned a correct first choice (56.1%).

[Review the evaluation method](docs/evaluation.md) · [Inspect all 180 groups](docs/benchmark-2026-12-22-89-models.csv) · [Verify with Python](docs/evaluation.md#verify-the-figures)

## AI content detection

In a separate test of 160 Chinese and English texts, Mike v3 flagged **46/80 AI-labeled inputs (57.5%)** and **6/80 historical human comparisons (7.5%)**. All six false positives came from the 20 English web articles published before 2018. [Read the content detection report](docs/content-2026-12-22.md) · [Inspect individual scores](docs/content-2026-12-22.csv)

## Privacy

- **Pasted replies** stay in the current tab. Your browser extracts the features and ranks the models. Reloading clears the replies.
- **API tools** send your API key and request to the AI Model Tester proxy, which forwards them to the public HTTPS endpoint you select. The browser scores fingerprint tests locally. The proxy code does not save API keys, request bodies or replies.
- **API Playground** saves connections, API keys and chats in this browser’s local storage. See [Privacy and data handling](docs/privacy-and-data.md) for removal instructions.

Read the official [Privacy Policy](https://aimodeltester.com/privacy) and [Terms of Use](https://aimodeltester.com/terms) for the full details.

## Documentation

- [Quick start](docs/quick-start.md)
- [How it works](docs/how-it-works.md)
- [Benchmark and verification](docs/evaluation.md)
- [Claude Sonnet 5.6 vs. 5.5 — first picks, rankings and replay data](docs/claude-sonnet-5-6/README.md)
- [DeepSeek V4.1 Flash 1214 vs. 1017 — data and verification](docs/deepseek-v4-1-flash-1214/README.md)
- [GPT-6.3 Astra vs. GPT-6.2 Astra — data and verification](docs/gpt-6-3-astra/README.md)
- [Claude Opus 5.6 vs. Sonnet 5.6 — fingerprint comparison and test results](docs/claude-5-6/README.md)
- [FAQ](docs/faq.md)
- [Privacy and data handling](docs/privacy-and-data.md)
- [Official documentation](https://aimodeltester.com/docs)

## Repository scope

This is the public documentation repository for AI Model Tester. It contains the project overview, guides and benchmark results. The hosted application and its full implementation are available at [aimodeltester.com](https://aimodeltester.com/). The documentation in this repository is open source under the [MIT License](LICENSE).

## Credits and acknowledgements

AI Model Tester builds on open research and open-source work in model fingerprinting:

- [Dubias](https://github.com/Ikaleio/dubias), formerly LM Fingerpoint Detector / LM Fingerprint Detector, provides scoring code and reference-material ideas.
- [ModelTrace](https://github.com/xqy2006/ModelTrace) contributed algorithm ideas and original data used upstream.
- [HLWY AI Checker](https://github.com/hanlinwenyuan/hlwy-ai-checker) inspired the approach of comparing number-choice patterns from official and third-party APIs.

## Links

- **Website**: [https://aimodeltester.com/](https://aimodeltester.com/)
- **Model detector**: [https://aimodeltester.com/](https://aimodeltester.com/)
- **API tester**: [https://aimodeltester.com/api-key-tester](https://aimodeltester.com/api-key-tester)
- **Sample Library**: [https://aimodeltester.com/models](https://aimodeltester.com/models)
- **Official docs**: [https://aimodeltester.com/docs](https://aimodeltester.com/docs)
