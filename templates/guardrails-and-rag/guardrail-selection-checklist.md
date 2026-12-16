# Guardrail selection checklist
**Book chapters:** 6 · **Status:** 🟡 Draft

## Purpose
Evaluate guardrail products or services for LLM applications and agents against the four checkpoints and three principles in Chapter 6.

## How to use it
Score each candidate. Test with your own data and attack scenarios (use the red-team scenario library) before deciding — vendor benchmarks alone are not enough.

---

**Scoring:** 0 = not supported · 1 = partial · 2 = fully supported

## Coverage of checkpoints
| Requirement | Candidate A | Candidate B | Candidate C |
|---|---|---|---|
| Inspects user input (jailbreak, direct injection, prohibited topics) | | | |
| Inspects retrieved documents and tool results (indirect injection) | | | |
| Strips hidden text, markup and invisible characters | | | |
| Inspects model output (secrets, PII, harmful content) | | | |
| Blocks or rewrites external links and images in responses | | | |
| Checks agent actions / tool calls against policy | | | |

## Effectiveness
| Requirement | A | B | C |
|---|---|---|---|
| Measured attack success rate on our scenarios (lower is better) | | | |
| Measured false refusal rate on our legitimate traffic | | | |
| Supports our languages (incl. Arabic and others we serve) | | | |
| Detection updated frequently against new attacks | | | |
| Resistant to adaptive attacks (vendor evidence + our tests) | | | |

## Operations
| Requirement | A | B | C |
|---|---|---|---|
| Added latency acceptable (ms) | | | |
| Cost at our expected volume | | | |
| Deployment model fits (SaaS / in our cloud / on-premises / sovereign) | | | |
| Data handling: no retention or training on our data | | | |
| Logs integrate with our SIEM / monitoring | | | |
| Policies configurable without vendor involvement | | | |

## Totals and decision
| | A | B | C |
|---|---|---|---|
| Total score | | | |
| Recommendation | | | |
