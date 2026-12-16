# Model intake checklist
**Book chapters:** 7 · **Status:** 🟡 Draft

## Purpose
Check a model before it is approved for use, whether it comes from a public hub, a vendor or an internal team.

## How to use it
Complete for every new model and every new version. A model may only enter the approved registry when all mandatory (★) items pass or have a documented exception.

---

## Model details
| Field | Entry |
|---|---|
| Model name and version | |
| Publisher | |
| Intended use | |
| Requested by | |

## Source and integrity
- [ ] ★ Publisher identity verified (official organization account, not a look-alike)
- [ ] ★ Download source recorded; checksum or signature verified
- [ ] ★ File format cannot execute code on load (or exception approved and isolated)
- [ ] ★ Model file scanned for malicious code
- [ ] License reviewed and compatible with intended use
- [ ] Model card / documentation reviewed (training data, limitations, known risks)

## Security and safety testing
- [ ] ★ Baseline red-team scan run (jailbreak, injection, leakage) — report ref: ______
- [ ] Backdoor and unexpected-behavior checks on representative inputs
- [ ] For predictive models: robust accuracy measured under relevant attacks
- [ ] For fine-tuned models: safety re-tested after fine-tuning (Chapter 5)
- [ ] Bias and false-refusal checks for supported languages

## Data protection
- [ ] ★ Where the model runs and where data is processed is known
- [ ] Provider contract covers data use, retention and training on customer data
- [ ] Personal data handling assessed (DPIA if required)

## Operations
- [ ] Update and deprecation policy known; change notifications arranged
- [ ] Added to AI-BOM of each system that uses it
- [ ] Advisory subscription set up

## Decision
| Result | Approved / Approved with conditions / Rejected |
|---|---|
| Conditions | |
| Reviewer | |
| Date | |
| Re-review due | |
