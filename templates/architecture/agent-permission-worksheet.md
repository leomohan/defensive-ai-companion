# Agent permission design worksheet
**Book chapters:** 7 · **Status:** 🟡 Draft

## Purpose
Design an AI agent's tools, permissions, identity and approval gates so that, if the agent is fooled, the damage is small.

## How to use it
Complete before building or approving an agent. Revisit whenever a tool or permission is added. Start from the task and grant only what it needs.

---

## 1. Agent and task
| Field | Entry |
|---|---|
| Agent name | |
| Task (one sentence) | |
| Acts on behalf of (user / service / team) | |
| Autonomy level (Chapter 11) | |

## 2. Identity and credentials
- [ ] Agent has its own identity (does not reuse a human's credentials)
- [ ] Credentials are short-lived and issued per task or session
- [ ] No secrets stored in prompts, configuration or agent memory
- [ ] Agent can never access more than the user it acts for
- [ ] Credentials can be revoked instantly (owner: ______)

## 3. Tools and permissions
| Tool | Needed for task? | Access (read / write / external) | Scope limits (folders, records, recipients, amounts) | Approval required? |
|---|---|---|---|---|
| | | | | |

> Remove any tool marked "not needed". Prefer read-only. Narrow every write and external action.

## 4. Lethal combination check
| Capability | Present? | If yes, how is it constrained? |
|---|---|---|
| Private data access | | |
| Untrusted content exposure | | |
| External action / communication | | |

If all three are present, choose a pattern (Chapter 7, section 7.5):
☐ Remove a leg ☐ Separate the roles ☐ Plan before reading ☐ Constrain outputs ☐ Taint tracking

## 5. Approval gates
| Action type | Gate? | Approver | What the approver sees |
|---|---|---|---|
| Irreversible (delete, send external, publish) | | | |
| Financial (pay, refund, purchase) | | | |
| Privileged (permissions, security, infrastructure) | | | |
| Unusual or triggered by untrusted content | | | |

## 6. Limits and circuit breakers
| Limit | Value |
|---|---|
| Max actions per hour | |
| Max spend per day | |
| Max external messages per hour | |
| Auto-pause condition | |
| Kill switch owner and method | |

## 7. Logging
- [ ] Every prompt, retrieved item, tool call and result logged with agent and user identity
- [ ] Logs retained for ____ days and accessible to security operations
