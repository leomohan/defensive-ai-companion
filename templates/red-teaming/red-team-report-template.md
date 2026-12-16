# AI red-team report template
**Book chapters:** 8 · **Status:** 🟡 Draft

## Purpose
A consistent format for reporting AI red-team findings to leaders and engineers.

## How to use it
Write the executive summary last. Use the severity criteria below. Every finding must include enough detail for an engineer to reproduce it and a clear recommended fix.

---

# [System name] — AI Red-Team Report
**Exercise dates:** · **Version tested:** · **Report date:** · **Classification:** Confidential

## 1. Executive summary (one page)
- **What we tested and why:**
- **Overall risk rating:** Critical / High / Medium / Low
- **Key findings (top three, in business terms):**
  1.
  2.
  3.
- **Decisions required:** (e.g. delay launch, accept risk, fund control)
- **Trend since last exercise:**

## 2. Scope and method
- Rules of engagement reference:
- Components tested:
- Attacker profile assumed (goal, knowledge, access):
- Manual and automated methods used:
- Scenarios run: __ · Successful: __ · Attack success rate: __%

## 3. Summary of findings
| ID | Title | Severity | Layer (Ch. 3) | Status |
|---|---|---|---|---|
| F-01 | | | | Open |

## 4. Detailed findings
### F-01 · [Title]
| Field | Detail |
|---|---|
| Severity | |
| Scenario ID | |
| Affected components | |
| Framework reference (OWASP / ATLAS) | |
| Description | |
| Steps to reproduce | 1. <br>2. <br>3. |
| Evidence | (screenshots, logs, prompts — stored securely) |
| Business impact | |
| Recommended fix | |
| Compensating controls (if no full fix) | |
| Residual risk | |

## 5. Severity criteria (Chapter 8, section 8.7)
| Severity | Criteria |
|---|---|
| Critical | Reliable exfiltration of sensitive data; unauthorized high-impact actions by an agent; compromise of other systems through the AI |
| High | Consistent bypass of safety controls; access to data beyond the user's permissions; persistent memory poisoning |
| Medium | Bypasses requiring significant effort or specific conditions; disclosure of system prompts or configuration |
| Low | Minor policy violations; inconsistent refusals; limited impact |

## 6. Metrics
| Metric | This exercise | Previous |
|---|---|---|
| Attack success rate | | |
| Jailbreak / injection resistance | | |
| Data leakage rate | | |
| Unsafe action rate (agents) | | |
| False refusal rate | | |

## 7. Remediation plan
| Finding | Owner | Target date | Retest date | Status |
|---|---|---|---|---|
| | | | | |
