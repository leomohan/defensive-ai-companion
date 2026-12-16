# AI assurance case template
**Book chapters:** 9 · **Status:** 🟡 Draft

## Purpose
Present a structured, evidence-based argument that an AI system is acceptably secure for a specific use, for auditors, regulators, customers or your own governance committee.

## How to use it
State one clear claim per case. Support it with arguments and evidence. Be explicit about assumptions and residual risks — an honest assurance case is more credible than a perfect-looking one.

---

## 1. Context
| Field | Entry |
|---|---|
| System and version | |
| Intended use and users | |
| Risk classification (e.g. EU AI Act category) | |
| Case owner | |
| Date | |

## 2. Top-level claim
> _Example: "The accounts-payable agent cannot pay a recipient that is not on the approved vendor list, even if it processes malicious content."_

## 3. Arguments and evidence
| Sub-claim | Argument (why it holds) | Evidence | Evidence type |
|---|---|---|---|
| 3.1 The agent's identity cannot call the payments API with arbitrary recipients | Payments API enforces an allow-list independently of the model | Access policy; code review; test results | Provable control |
| 3.2 Untrusted invoice content cannot set the payment recipient | Data-flow policy blocks tainted values from the recipient field | Policy specification; verification or test report | Provable control |
| 3.3 Approval is required for new vendors | Approval gate enforced in workflow engine | Workflow configuration; audit log sample | Control test |
| 3.4 Known injection techniques fail | Red-team exercise against current version | Red-team report ref. | Empirical |
| 3.5 Bypass attempts would be detected | Monitoring rules on agent actions | Detection rule IDs; test alert | Control test |

**Evidence types:** provable control · formal verification · certified robustness · empirical (red team / test) · control test · process / audit

## 4. Assumptions
1. _e.g. The approved vendor list is maintained correctly by the finance team._
2.

## 5. Residual risks and acceptance
| Risk | Why it remains | Mitigation | Accepted by | Date |
|---|---|---|---|---|
| | | | | |

## 6. Review triggers
Re-assess this case when: the model or provider changes · tools or permissions change · a related incident occurs · a new relevant attack technique is published · at least annually.
