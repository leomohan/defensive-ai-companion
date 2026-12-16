# AI threat-modeling worksheet
**Book chapters:** 3 · **Status:** 🟡 Draft

## Purpose
A quick, one-session threat model for a single AI system, so you can decide which defenses matter most before it goes live.

## How to use it
Run it as a 60–90 minute workshop with the system owner, an AI engineer, a security analyst and a business user. Repeat whenever the model, data sources, tools or users change. For a deeper exercise, use the six-question canvas from Chapter 4.

---

## 1. System summary
| Field | Answer |
|---|---|
| System name | |
| Owner (accountable person) | |
| Business purpose | |
| Users (internal / external / both) | |
| Model(s) and provider | |
| Hosting (SaaS / cloud / on-premises / device) | |
| Autonomy level (1 assists · 2 recommends · 3 acts, reviewed · 4 acts autonomously) | |
| Date / version reviewed | |

## 2. The "lethal combination" check (Chapters 2 and 4)
| Capability | Present? (Y/N) | Details |
|---|---|---|
| Access to private or sensitive data | | |
| Exposure to untrusted content (web, email, uploads, other agents) | | |
| Ability to act or communicate externally | | |

> If all three are **Y**, treat prompt injection and data exfiltration as your top-priority risks, and see Chapter 7, section 7.5.

## 3. Attack surface
Tick every path by which content reaches the AI system.
- [ ] Direct user prompts
- [ ] Uploaded files
- [ ] Documents in a knowledge base (RAG)
- [ ] Email or messaging
- [ ] Web pages or search results
- [ ] Tool or API responses
- [ ] Other agents
- [ ] Training or fine-tuning data
- [ ] Third-party models, plugins or MCP servers

## 4. Risk register
Score likelihood and impact from 1 (low) to 5 (high). Risk = L × I.

| # | Attack (Chapter 2 family) | Attacker goal | Entry point | L | I | Risk | Existing controls | Planned controls | Owner |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Indirect prompt injection | Integrity / privacy | | | | | | | |
| 2 | Sensitive data disclosure | Privacy | | | | | | | |
| 3 | Jailbreak / misuse | Misuse | | | | | | | |
| 4 | Agent tool misuse | Integrity | | | | | | | |
| 5 | Data or knowledge-base poisoning | Integrity | | | | | | | |
| 6 | Supply-chain compromise | Integrity | | | | | | | |
| 7 | Denial of wallet | Availability | | | | | | | |
| 8 | | | | | | | | | |

## 5. Defense-in-depth coverage (Chapter 3)
| Layer | Controls in place | Gaps |
|---|---|---|
| 1. Data and supply chain | | |
| 2. Model | | |
| 3. Input and context | | |
| 4. Output and action | | |
| 5. Monitoring and response | | |

## 6. Decision
- [ ] Approved to proceed
- [ ] Approved with conditions: ______
- [ ] Not approved until: ______

| Role | Name | Date |
|---|---|---|
| System owner | | |
| Security reviewer | | |
