# Frequently asked questions

### Is AI Model Tester free?

Yes. The web tools are free to use at [aimodeltester.com](https://aimodeltester.com/).

### Do I need to create an account or log in?

No login is required for the chat-reply detector. Open the detector, copy the prompts, and paste the model's replies.

### Do I need an API key?

No for the chat-reply detector. You can test a model in any chat interface by pasting its replies, even if you do not have API access.

The API endpoint tester and API connection check are for developers who want to test an endpoint. Both use the site proxy to forward your key to your chosen endpoint. A fingerprint test also sends the requested model ID and test prompts. [See what each tool sends and saves](privacy-and-data.md).

### How accurate is the detector?

In the December 22, 2026 fingerprint benchmark, the correct model ranked first in **164 of 176 completed three-reply tests (93.2%)** and in the top three in **173 of 176 (98.3%)**. The evaluation allowed retries. [See the results, including incomplete tests and first attempts](evaluation.md).

### Can it tell if a reseller or aggregator API is substituting a model?

AI Model Tester helps you check. If a reseller or aggregator claims to serve a particular model, the detector compares the replies with known model fingerprints and ranks the closest matches in its library. It can surface a mismatch, but it cannot prove a provider's intent or internal routing.

### Can it show which model an app uses when the app hides the model name?

Yes. If you can send the test prompts in the app and get replies, you can paste those replies into the detector. The ranking gives an estimate of the closest known model match without relying on the app's displayed model name.

### Why do I need three replies?

Three complete replies give the detector more evidence and allow relative confidence when calibration is available. You can still run an early ranking with one or two usable replies using **Force detection**.

### Why does a reply fail the count check?

Each card requires at least 80 valid integers or 55% of the requested count, rounded up, whichever is higher. A 300-integer prompt needs 165 valid integers. Replies that are cut short, produced by code, sorted, or rearranged may also fail the sequence checks and return **Insufficient evidence**.

### Are my replies uploaded or stored?

For chat-reply tests, the reference data is downloaded and scoring happens in your browser. Pasted replies stay in the current tab's temporary state and are cleared when you reload the page. For full details about the API tools and data handling, read the official [Privacy Policy](https://aimodeltester.com/privacy).

### Which models are supported?

See the live [Sample Library](https://aimodeltester.com/models) for the current list of model versions and families. The library is updated as new reference material is added.

### Is the application source code in this repository?

No. This repository contains the public project overview and documentation. The hosted app is available at [aimodeltester.com](https://aimodeltester.com/), and the documentation here is open source under the MIT License.

### Where can I find more help?

- [Official documentation](https://aimodeltester.com/docs)
- [Quick start](https://aimodeltester.com/docs/quick-start)
- [Sample Library](https://aimodeltester.com/models)
- [Terms of Use](https://aimodeltester.com/terms)
