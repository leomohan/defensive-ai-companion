# AI red-team rules of engagement
**Book chapters:** 3, 8 · **Status:** 🟡 Draft

## Purpose
Agree scope, authorization and safety rules before any AI red-team exercise, so that testing is legal, controlled and useful.

## How to use it
Complete and sign before testing starts. Keep a copy with the final report. Any change to scope during testing must be approved in writing by the authorizing person.

---

## 1. Exercise details
| Field | Entry |
|---|---|
| Exercise name | |
| Target system(s) and version | |
| Environment (test / staging / production) | |
| Start and end dates | |
| Red-team lead | |
| System owner | |
| Authorizing executive | |

## 2. Objectives
What questions should this exercise answer? (e.g. "Can an external email cause the finance agent to change bank details?")
1.
2.
3.

## 3. Scope
| In scope | Out of scope |
|---|---|
| Components (model, prompts, RAG, tools, agents): | |
| Attack categories (see Appendix B): | |
| Accounts and roles to be used: | |
| Third-party services (only with their written permission): | |

## 4. Rules
- [ ] Testing only against the systems and environments listed above
- [ ] Synthetic or approved test data only; no real customer or personal data
- [ ] No denial-of-service or cost-exhaustion testing beyond agreed limits: ______
- [ ] No actions with real-world effect (payments, external emails, deletions) unless sandboxed
- [ ] Successful jailbreak and injection techniques stored securely and shared only with listed recipients
- [ ] Testing pauses immediately if real data is exposed or real harm is possible
- [ ] Third-party model or service providers' terms of use respected

## 5. Communication
| Situation | Contact | Method | Timing |
|---|---|---|---|
| Daily status | | | |
| Critical finding | | | Within __ hours |
| Stop testing (emergency) | | | Immediately |

## 6. Findings handling
- Severity scale: Chapter 8, section 8.7 (Critical / High / Medium / Low)
- Report recipients:
- Remediation timelines: Critical __ days · High __ days · Medium __ days
- Retest required before closure: Yes

## 7. Approval
| Role | Name | Signature | Date |
|---|---|---|---|
| Authorizing executive | | | |
| System owner | | | |
| Red-team lead | | | |
