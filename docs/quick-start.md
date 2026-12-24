# Quick start

This guide walks through the two main tests in AI Model Tester:

1. Testing a chatbot or app from its chat replies.
2. Testing an API endpoint with your own endpoint details.

Website: [https://aimodeltester.com/](https://aimodeltester.com/)

## Test chat replies

Use this when you can chat with a model in a web app, desktop client, or internal interface.

1. **Open the detector** at [https://aimodeltester.com/](https://aimodeltester.com/).
2. **Copy a prompt** from one of the three sample cards. Send the prompt as written in a fresh chat with the model you want to check.
3. **Paste the full reply** into the card that supplied the prompt. Keep the reply as one block and preserve the original order of the numbers.
4. **Repeat for the remaining prompts** in separate fresh chats with the same model selected.
5. **Select Detect** after filling all three cards. With one or two usable replies, select **Force detection** to run a partial check.

The detector ranks the models in the reference library by how closely their fingerprints match your replies.

### Keep the test consistent

- If you test an assistant inside a project or app, note any custom instructions, presets, or settings that stay active.
- To compare two chat products, reuse the same prompts with **Edit replies** and replace the replies with the second product's answers.
- Use **Start over** to generate a new prompt set and clear old replies.

### If a reply is too short

Each card requires at least **80 valid integers** or **55% of the requested count**, rounded up, whichever is higher. For a prompt asking for 300 integers, at least 165 valid integers are needed.

If a reply ends early, open a fresh chat, send the prompt again, and wait for the complete answer. Then use **Edit replies** to replace that one reply without changing the prompts.

## Test an API endpoint

Have your endpoint URL, API key and model ID ready. The [site proxy](privacy-and-data.md) forwards your key and requests to the endpoint. Your browser scores the replies.

1. Open the [API tester](https://aimodeltester.com/api-key-tester).
2. Enter the **endpoint URL**, **API key**, and **model ID** or deployment alias.
3. Use **Fetch models** if you want to see model IDs reported by the endpoint.
4. Change **API format** if the provider needs a specific protocol.
5. Select **Check model fingerprint**. The tester sends three generation requests and scores the replies when they arrive.

To check only the connection and list available models without running a fingerprint test, use [API Key Check](https://aimodeltester.com/api-key-check).

## Reading the result

| Usable replies | How to read it |
| --- | --- |
| Zero | Collect complete replies that meet each card's minimum count. |
| One or two | Select **Force detection** for an early ranking or add the remaining replies for a full test. |
| Three | The detector ranks the candidates and shows relative confidence when calibration is available. |

### Checking an unexpected result

- Check whether that exact version is in the [Sample Library](https://aimodeltester.com/models).
- Repeat the test with three complete replies and the same settings.
- If the result says **Insufficient evidence**, collect a fresh set of complete replies and try again.

## Next steps

- [How it works](how-it-works.md)
- [FAQ](faq.md)
- [Official quick start](https://aimodeltester.com/docs/quick-start)
