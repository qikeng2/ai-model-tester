# Harder chess puzzles for AI Intelligence Test

December 31, 2026 · [Try the test](https://aimodeltester.com/ai-intelligence-test) · [Previous 37 positions](../README.md) · [Candidate bank](../challenge-bank/README.md)

**GPT-6.3 Astra High solved 5 of 16 Level 4 positions in two fresh Codex sessions.** It scored 4/8 and 1/8 on disjoint sheets made entirely of Level 4 puzzles. On a new mixed sheet it scored 4/8. These three checks are separate from the leaderboard.

[Original prompts](prompts.json) · [Current website prompts](opus-prompts.json) · [Final replies and token usage](runs.json) · [Sheet scores](summary.csv) · [Individual answers](attempts.csv) · [Website data](leaderboard.json) · [Mixed draw distribution](mixed-replay.csv)

## What changed

Each prompt asks the model to work from the current message alone, without earlier chats, saved memories, project context or answers to other puzzles. It explicitly prohibits code, shell commands, search, calculators, files, APIs, chess engines, analysis boards, tablebases, puzzle databases and help from other models or agents. Each prompt lists the number of moves required in each answer.

The [previous draw](../mixed-replay.csv) offered five Level 4 positions in the mixed test. GPT-6.3 Astra High solved all five in both passes. The only first-pass miss, J8LXs, belonged to Level 3.

Levels 1 and 2 retain their 25 positions. Level 1 asks for mate in one. Level 2 gives the opponent's reply and asks for both moves. Levels 3 and 4 each use 16 new positions from the [Lichess database](https://database.lichess.org/#puzzles) under CC0. Level 3 keeps all 16 positions on the original mixed sheets. The [original source rows](../challenge-bank/boards.json) and [32 additional positions](extra-boards.json) include ratings, game links and solution lines.

Both harder levels ask for one best move from a FEN without revealing the defense. Level 3 uses positions rated 2150 to 2350. Level 4 starts at 2620 and requires a move that neither captures nor gives check. These ratings describe the puzzles. They cannot guarantee which problems a model will find hard.

## How we chose Level 4

Our goal was to distinguish strong reasoning settings on the hardest puzzles while retaining an easy first level. We checked how often a setting got at least one of the two Level 1 puzzles right on each mixed sheet. For Level 4 our target was fewer than 40% correct on fresh runs by a strong model, at most six solves on 16 boards. We kept the recorded scores even when a setting missed a target.

We screened 80 Level 4 positions using GPT-6.3 Astra High. For the 16 original mixed positions we used two [candidate study](../challenge-bank/README.md) observations plus a mixed and a single-level observation from [calibration](calibration/summary.csv). The 32 reserve positions have one earlier and one new observation each. We took the 32 highest-rated remaining eligible positions in the same source sample and ran each twice with different groupings. The extra 32 use the same Lichess filters as the earlier Level 4 bank.

We sorted the [screening table](screening.csv) by solve fraction, then by more observations, higher Lichess rating and puzzle ID. We initially took the lowest 16, pairing the first with the last and continuing inward. On that [challenge set](challenge/prompts.json), GPT-6.3 Astra High scored 1/16 in mixed sessions and 2/16 on the Level 4 sheets. The [recorded replies](challenge/runs.json) and [answer table](challenge/attempts.csv) show how close this was to zero.

For the final set we kept the first 12 in that ranking and added the four candidates with three solves in four screening observations. This gives strong models a chance to distinguish themselves. We did not use Low or Off results for selection. We reran the four changed mixed sheets and the one changed Level 4 sheet. Four mixed sheets and two checks were identical, so we retained all available Codex and DeepSeek replies on those prompts. We tested each named GLM effort on all eight final mixed sheets. The two comparisons overlap. The [challenge summary](challenge/summary.csv) includes every completed reply for that selection. No screening answer supplies a leaderboard cell. The [screening prompts](screen-prompts.json) and [screening replies](screen-runs.json) remain separate.

Selection used the same model we later measured. The study measures performance on a deliberately difficult set. The sample is too small to estimate every model's overall chess ability or guarantee a difficulty ceiling for future runs.

## Scores on 57 distinct boards

The L1 sheets column counts the eight mixed sheets on which a model solved at least one Level 1 position.

| Model | Effort | Level 1 | L1 sheets | Level 2 | Level 3 | Level 4 | Total | Replay mean / 8 | Replay 8/8 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| GPT-6.3 Astra | high | 16/16 | 8/8 | 8/9 | 11/16 | 5/16 | 40/57 | 5.778 | 2.971% |
| GPT-6.3 Astra | low | 16/16 | 8/8 | 6/9 | 11/16 | 1/16 | 34/57 | 4.833 | 0.000% |
| GPT-6.2 Astra | high | 16/16 | 8/8 | 7/9 | 10/16 | 2/16 | 35/57 | 5.056 | 0.182% |
| DeepSeek V4.1 Flash | high | 16/16 | 8/8 | 6/9 | 4/16 | 1/16 | 27/57 | 3.958 | 0.000% |
| DeepSeek V4.1 Flash | low | 16/16 | 8/8 | 3/9 | 4/16 | 1/16 | 24/57 | 3.292 | 0.000% |
| DeepSeek V4.1 Flash | off | 2/16 | 2/8 | 0/9 | 1/16 | 0/16 | 3/57 | 0.375 | 0.000% |
| GLM 5.3 Flash | high | 14/16 | 8/8 | 1/9 | 0/16 | 0/16 | 15/57 | 1.972 | 0.000% |
| GLM 5.3 Flash | medium | 14/16 | 8/8 | 1/9 | 0/16 | 0/16 | 15/57 | 1.972 | 0.000% |
| GLM 5.3 Flash | low | 8/16 | 5/8 | 0/9 | 0/16 | 0/16 | 8/57 | 1.000 | 0.000% |
| Grok 4.7 | high | 14/16 | 8/8 | 1/9 | 4/16 | 0/16 | 19/57 | 2.472 | 0.000% |
| Grok 4.7 | low | 15/16 | 8/8 | 2/9 | 9/16 | 3/16 | 29/57 | 3.819 | 0.018% |

Each mixed sheet contains two puzzles per level. The eight sheets cover 57 distinct positions in 64 slots per setting. We keep the first complete reply in the requested format for each sheet, including its wrong answers. When a position appears more than once we take the lowest sheet number. The [attempt table](attempts.csv) marks those rows with `selected=1`. A wrong first move ends the comparison on that puzzle. The raw reply preserves any second move. As on the website, case and trailing check or mate markers do not affect scoring. Each point requires an exact match with the recorded UCI solution. Level 2 requires both moves. Alternative lines receive no engine evaluation.

The last two columns replay the selected moves over 33,177,600 possible initial mixed sets. These sets choose one of eight ladder mates, one of eight other mates, two of nine Level 2 boards and two of 16 boards from each harder level. The calculation ignores order and recent draw history. A fresh chat can respond differently. GPT-6.3 Astra High's perfect-score share in this replay changed from 71.43% to 2.971%. Both the positions and the task changed.

## Response format and retries

The table counts replies from the eight mixed prompts. We requested eight strings in a JSON array with two moves in slots 3 and 4 and one move elsewhere. We repeated incomplete or malformed replies with the same prompt and no answer feedback. We kept the first complete answer even if it scored zero. The totals exclude the three independent High checks and requests that never produced a final reply.

| Model group | Effort | Replies | Complete on first reply | Complete after retries | Sheets in rankings |
| --- | --- | ---: | ---: | ---: | ---: |
| gpt-6.3-astra | high | 8 | 8/8 | 8/8 | 8/8 |
| gpt-6.3-astra | low | 8 | 8/8 | 8/8 | 8/8 |
| gpt-6.2-astra | high | 8 | 8/8 | 8/8 | 8/8 |
| deepseek-v4.1-flash-1214 | high | 8 | 8/8 | 8/8 | 8/8 |
| deepseek-v4.1-flash-1214 | off | 11 | 5/8 | 8/8 | 8/8 |
| deepseek-v4.1-flash-1214 | low | 8 | 8/8 | 8/8 | 8/8 |
| z-ai/glm-5.3-flash | high | 16 | 3/8 | 8/8 | 8/8 |
| z-ai/glm-5.3-flash | medium | 25 | 4/8 | 8/8 | 8/8 |
| z-ai/glm-5.3-flash | low | 43 | 1/8 | 8/8 | 8/8 |
| grok-4.7 | high | 8 | 8/8 | 8/8 | 8/8 |
| grok-4.7 | low | 8 | 7 confirmed, 1 unknown | 8/8 | 8/8 |

A setting needs eight complete sheets to enter the comparison. An incomplete reply earns no sheet score. Scores therefore measure chess accuracy conditional on following the requested format. See the sheet scores for format failures and the original replies for missing moves.

## Output format check

We tested a prompt variant on GLM 5.3 Flash [Low](format-low.json) and [High](format-high.json). We appended a JSON template and a move-count reminder after the last board of each mixed prompt. We kept the eight boards, rules, effort and reasoning budget the same within each pair. We used the original chat API for this comparison. The variant supplies no ranking data.

We compared the first final reply for each version on sheets where both produced a reply. We retried requests without a final reply up to twice for the variant. We kept every malformed final reply. A wrong chess move in the required format counts as complete here.

| Effort | Prompt | Complete | Missing second move only | Invalid JSON | Wrong array shape | Other move format |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| low | Original | 1/8 | 2 | 2 | 1 | 2 |
| low | Template | 4/8 | 2 | 1 | 0 | 1 |
| high | Original | 3/8 | 0 | 4 | 0 | 1 |
| high | Template | 6/8 | 2 | 0 | 0 | 0 |

The second move column counts sheets whose only issue was a missing follow-up on puzzle 3, puzzle 4 or both. The array shape column counts valid JSON that did not contain exactly eight strings. The remaining format errors include invalid UCI moves and extra text inside move strings.

We ran the Low comparison first, then checked the same template on High. The variant ran later than the originals. One pair per set and setting cannot isolate wording from normal variation. See the first matching reply for each set and effort in [runs.json](runs.json) and append the exact suffix in the trial file to the matching [prompt](prompts.json) to reconstruct the comparison.

## GLM thinking settings

The three GLM groups use the first complete response per sheet. We obtained all 16 High and Medium sets and seven Low sets from the chat API. After 12 requests without a complete reply on Low set 8, we used Claude Code CLI 2.1.346 to request glm-5.3-flash at Low on that same prompt. The CLI sent no tools and used adaptive thinking with up to 16,384 output tokens. Its first attempt could not be verified. The second produced a complete single-turn answer. It is the only CLI reply in the GLM rankings.

The [CLI trials](glm-cli.json) include that same reply, other final replies and requests without a verified answer. We stopped those trials before covering all eight sets at each effort. Their results do not replace complete chat replies. The model group in the CSVs combines the two GLM IDs. The requested_model column and the raw runs give the ID used for each request. The change in client and reasoning settings limits comparisons.

On the chat API we requested `reasoning_effort` values `low`, `medium` and `high` on the same eight prompts. We set `thinking_token_budget` to 8192 per prompt on that API. The labels record the requested settings. They do not measure the reasoning a model performed. The usage values below include format failures and cover only that API.

| Requested effort | Replies reporting reasoning tokens | Minimum | Maximum | At the cap |
| --- | ---: | ---: | ---: | ---: |
| high | 16 | 8192 | 8192 | 16 |
| medium | 25 | 8190 | 8192 | 24 |
| low | 42 | 0 | 8192 | 37 |

The [separate budget trials](budget-trials.json) omitted the named effort. The earlier [8K results](https://github.com/qikeng2/ai-model-tester/tree/8c1fddc8da7428ed6eaafa1606961f28f5bb12c5/docs/ai-intelligence-test/v6) remain available. We stopped the 2K and 16K trials when we switched to comparing named settings. These trials supply no scores for the new GLM rows.

## Independent checks

With the recorded prompts, GPT-6.3 Astra High scored 6, 7, 6, 5, 6, 5, 6, 6 out of eight on the eight final mixed sheets. It earned 8/8 on 0 of them.

The mixed sheets from the earlier candidate study produced 12/16 at Level 3 and 10/16 at Level 4 for GPT-6.3 Astra High. In the [regrouped run](../challenge-bank/summary.csv) these became 11/16 and 6/16. Across both rounds, 2 of 16 mixed sheets were perfect. The two rounds reused the same 32 hard positions.

For the new checks, we built a mixed sheet by taking slot 1 from sheet 1, slot 2 from sheet 3, then slots 3 to 8 from sheets 5, 7, 2, 4, 6 and 8 respectively. For the two Level 4 sheets we split all 16 positions in their original order. These three checks do not enter the displayed rankings. See the [sheet scores](summary.csv).

## Grok 4.7 High and Low

We ran all [eight mixed prompts](opus-prompts.json) at each thinking level. Each run started in a new private chat in the Grok web app. The model and thinking level use the leaderboard labels. We left the requested model ID blank because these runs used the web app. The app did not report token counts. We recorded the first complete answer on each sheet, including illegal moves. The interface showed no tool activity on the scored replies. We could not inspect server-side tools.

At High, the first request on sheet 8 ended without a final answer. We used the same prompt in a new private chat for that sheet. A separate Build Beta trial on sheet 1 also ended without an answer. Both failures are in [unscored requests](unscored-requests.json). Neither supplied a score.

At Low, we captured only six answers on the first try at sheet 1. We could not verify the full reply, so we excluded the partial text and sent the same prompt in a new chat. A usage limit interrupted sheet 5 before a reply arrived. We resumed with the same prompt after the limit reset. The [request log](unscored-requests.json) preserves both events. Neither affected the scores.

## Claude Opus 5.6 follow-up

The [eight prompts](opus-prompts.json) match the current website. Only the opening sentence differs from the original mixed prompts. We used Claude Code CLI 2.1.346 with adaptive thinking, a single turn, an empty tool list and fresh sessions. We checked the requested model, effort and exact user message before each request. High and Low refer to the requested effort. Output limits apply to the entire response.

The first seven attempts on fixed sheets yielded no complete replies. Four High connections closed before a final reply. Three Low requests ended with the stop reason MAX_TOKENS. The last Low request allowed 128,000 output tokens and reported 99,506.

We ran a [shorter prompt](opus-short.json) with no other benchmark request in progress. High returned a complete array in 929.7 seconds and reported 101,780 output tokens. It solved **1/8**. Its first moves on puzzles 3, 4, 7 and 8 were illegal. Run the verifier with `--legal` to check those moves against the starting positions. This trial uses a different combination of positions. The change in wording and puzzle selection prevents us from isolating the effect of concurrency. The result stays separate from the rankings.

The [request log](opus-requests.json) records each attempt separately. The concurrent_requests field indicates whether another request from this study overlapped the run. MAX_TOKENS records the stop reason returned by the service. Reported usage can fall below the requested output limit. STREAM_CLOSED means the connection ended before we received a final reply. The token counts are the service's reported usage, which can be incomplete after a disconnect. Neither event earns a score. A setting needs a complete reply for every sheet to enter the rankings.

## Compare a new model

Run `python -B evaluate.py --site-prompts` for the current opening sentence. Use `--prompts` to reproduce the earlier wording. Send each mixed prompt in a fresh chat. Store the replies in a JSON object with keys `mix-01` through `mix-08`. Each value can be the answer array or its JSON string. Run `python -B evaluate.py replies.json` to see each sheet, the Level 1 check and the four scores on distinct positions. Keep these eight sheets fixed across models.

The format check for these fixed runs requires the JSON requested by the prompt. We do not compare individual puzzle scores from malformed sheets. The website also allows people to paste one move string per line.

## How to reproduce

- Start each prompt in a fresh session. For command-line runs use an empty working directory. See the client-specific checks above. We kept 154 final replies, including 63 that failed the format check.
- We ran the final prompts in fresh sessions. Each run record contains the SHA-256 digest of the exact UTF-8 user prompt with LF line breaks and no trailing newline. The [original prompts](prompts.json) have a longer opening sentence. Grok used the [current website prompts](opus-prompts.json), which start with “Solve all 8 chess puzzles in one reply.” The rules and positions on the eight mixed sheets are otherwise identical. Random draws can combine positions from several sheets. The providers and system instructions differ across clients.
- We used Codex CLI 0.180.0 with the [same isolation options](../README.md#reproduction-details) for the GPT settings. Each invocation received one prompt over standard input, with web search, memory reads, subagents and project documentation disabled.
- We requested deepseek-v4.1-flash-1214 at High, Low and Off in DeepSeek Harness 0.2.2-rc.1. After quota errors, we kept the completed sets and retried the missing ones with a second connection. Those measurements carry the flag `supplement`. Both connections requested the same model ID and used the same prompts. The service change limits comparisons across settings.
- We requested z-ai/glm-5.3-flash through the chat completions API. We sent one user message and supplied no tools. Each named run records both parameters. In budget trials, 2K, 8K and 16K mean 2048, 8192 and 16384 respectively. Default means the field was omitted. We kept the Responses API trials separate from the ranked chat completions.
- Sessions overlapped. Durations cannot support a latency comparison. An empty usage object means the session returned a final answer without token counts.
- From this folder run `python -B verify.py` with Python 3.10 or newer. The script checks the source records and reconstructs the prompts, scores, leaderboard and mixed draw distribution. Add `--legal` with chess 1.11.2 installed to replay all 128 Lichess solution lines. To compare a website build, add `--check-site PATH_TO_INTELLIGENCE_CHALLENGE_JSON`.

## Earlier prompts and excluded runs

- The [shorter prompt](original.json) and [intermediate prompt](intermediate.json) files preserve the exact questions, final replies and recorded cancellations from earlier stages. The shorter prompt includes 16 GPT-6.3 Astra replies from the candidate study and separate GLM trials in Codex, including the glm-latest alias. The intermediate prompt added explicit tool restrictions before the rule about prior context.
- The [earlier Ant Digital trials](excluded-ant.json) include the original eight Off replies from the candidate study. The subsequent Off trials repeated mix-03. These files overlap with the candidate study and should not be added to its counts.
- [Calibration prompts](calibration/prompts.json), [replies](calibration/runs.json), [sheet scores](calibration/summary.csv), [answers](calibration/attempts.csv) and [service errors](calibration/unscored-requests.json) cover the earlier Level 4 group with the final instructions. GPT-6.3 Astra High solved 9/16 in mixed sheets and 10/16 on two Level 4 sheets. We stopped the official DeepSeek route after a quota error.
- [Unscored requests](unscored-requests.json) lists transport or service failures during the final round. A request without a complete final reply cannot supply a chess score. Earlier sessions that tried to call tools were also excluded. A response can fail the exact JSON requirement here even if the interactive form can read its moves from separate lines.
