# Security-by-design checklist for AI systems
**Book chapters:** 7 · **Status:** 🟡 Draft

## Purpose
A ten-point design review for any AI system, summarizing Chapters 4–8.

## How to use it
Use at design review and again before launch. Any 'No' needs an owner and a date, or a documented risk acceptance.

---

| # | Area | Question | Yes / No / N/A | Evidence or action |
|---|---|---|---|---|
| 1 | Threat model | Has the system been threat-modeled using the six questions of Chapter 4? | | |
| 2 | Supply chain | Is there an AI-BOM, and are all models, datasets and tools from approved sources? | | |
| 3 | Model | Is the model robust to the attacks that matter, tested adaptively? | | |
| 4 | Inputs and outputs | Are guardrails in place at every entry and exit point (Chapter 6)? | | |
| 5 | Privilege | Does each agent have its own identity, minimal tools and minimal permissions? | | |
| 6 | Lethal combination | Is the combination of private data, untrusted content and external action broken by design? | | |
| 7 | Approval | Do irreversible, financial and privileged actions require human approval? | | |
| 8 | Limits | Are there rate, volume and cost limits, and a tested kill switch? | | |
| 9 | Traceability | Can every output and action be traced to its inputs, sources and decisions? | | |
| 10 | Testing | Is the system red-teamed before release and after every significant change (Chapter 8)? | | |

| Reviewer | Date | Result |
|---|---|---|
| | | Pass / Pass with actions / Fail |
