# Frequently asked questions

### Is AI Model Tester free?

Yes. The web tools are free to use at [aimodeltester.com](https://aimodeltester.com/).

### Do I need to create an account or log in?

No login is required for the chat-reply detector. Open the detector, copy the prompts, and paste the model's replies.

### Do I need an API key?

The chat detector works without an API key. Send each prompt in a fresh chat and paste the three replies into the detector.

The API endpoint tester and API connection check both use the site proxy to forward your key to your chosen endpoint. A fingerprint test also sends the requested model ID and test prompts. [See what each tool sends and saves](privacy-and-data.md).

### How accurate is the detector?

In the December 22, 2026 fingerprint benchmark, the correct model ranked first in **164 of 176 completed three-reply tests (93.2%)** and in the top three in **173 of 176 (98.3%)**. The evaluation allowed retries. [See the results, including incomplete tests and first attempts](evaluation.md).

### How do I check which model a reseller or aggregator API serves?

Open [API Model Check](https://aimodeltester.com/api-key-tester), enter the base URL, API key and model ID your app uses, then select **Check model fingerprint**. The results show the model you requested alongside the closest fingerprint match across all three replies.

### Can it show which model an app uses when the app hides the model name?

Send each prompt in a separate chat in the app. Paste the replies into the [detector](https://aimodeltester.com/) and select **Detect** to see which model fingerprints match most closely.

### Why do I need three replies?

In the [December 22 benchmark](evaluation.md), the correct version ranked first in 141 of 176 tests with one reply, 156 with two and 164 with three. Select **Force detection** for an early ranking with one or two replies.

### Why does a reply fail the count check?

Each card requires at least 80 valid integers or 55% of the requested count, rounded up, whichever is higher. A 300-integer prompt needs 165 valid integers. Replies that are cut short, produced by code, sorted, or rearranged may also fail the sequence checks and return **Insufficient evidence**.

### Are my replies uploaded or stored?

For chat-reply tests, the reference data is downloaded and scoring happens in your browser. Pasted replies stay in the current tab's temporary state and are cleared when you reload the page. For full details about the API tools and data handling, read the official [Privacy Policy](https://aimodeltester.com/privacy).

### Which models are supported?

The [Sample Library](https://aimodeltester.com/models) lists the supported model versions and families.

### Is the application source code in this repository?

No. This repository contains the public project overview and documentation. The hosted app is available at [aimodeltester.com](https://aimodeltester.com/), and the documentation here is open source under the MIT License.

### Where can I find more help?

- [Official documentation](https://aimodeltester.com/docs)
- [Quick start](https://aimodeltester.com/docs/quick-start)
- [Sample Library](https://aimodeltester.com/models)
- [Terms of Use](https://aimodeltester.com/terms)
