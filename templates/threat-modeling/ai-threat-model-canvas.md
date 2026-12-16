# AI threat-model canvas
**Book chapters:** 4 · **Status:** 🟡 Draft

## Purpose
A one-page canvas based on the six threat-model questions in Chapter 4, section 4.2. Use it for a structured, repeatable threat model that can be compared across systems.

## How to use it
Fill one canvas per AI system. Work top to bottom; each question builds on the previous one. Keep answers short — this is a map, not an essay. Attach it to the system's record in your AI inventory.

---

| 1. What is the system and what does it do? | 2. What assets does it touch? |
|---|---|
| Purpose: <br>Users: <br>Model(s): <br>Data sources: <br>Tools and actions: <br>Autonomy level: | Data (and classification): <br>Credentials and identities: <br>Systems it can change: <br>Decisions it influences: |

| 3. Where does untrusted content enter? | 4. Who might attack it, and why? |
|---|---|
| User input: <br>Documents / RAG: <br>Email / web: <br>Tool results: <br>Other agents: | Adversary: Goal (integrity / availability / privacy / misuse): <br>Adversary: Goal: <br>Knowledge (black / gray / white box): <br>Access: |

| 5. What could go wrong? | 6. What limits the damage? |
|---|---|
| Scenario → OWASP / ATLAS reference <br>1. <br>2. <br>3. <br>4. | Data and supply chain: <br>Model: <br>Input and context: <br>Output and action: <br>Monitoring and response: |

## Constraints that shape realistic attacks
| Constraint | Notes |
|---|---|
| Functional constraint (what must the attack preserve? e.g. malware must still run) | |
| Query budget (attempts before rate-limiting or detection) | |
| Access to data pipeline (training, fine-tuning, retrieval) | |

## Lethal combination
Private data ☐ · Untrusted content ☐ · External action ☐ → If all three are ticked, record which design pattern from Chapter 7 (section 7.5) breaks the combination: ______

## Review
| Reviewed by | Date | Next review due |
|---|---|---|
| | | |
