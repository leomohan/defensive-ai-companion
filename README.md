# Defensive AI — Companion Repository

Hands-on labs, templates, checklists and primers for the book
**_Defensive AI: Securing Machine Learning, LLMs and AI Agents Against Adversarial Threats_** by Mohan Krishnamurthy.

The book contains no code. Everything hands-on lives here. **You can read the whole book without this repository**; use it when you want to go deeper.

> ⚠️ **Use responsibly.** Labs use deliberately vulnerable, isolated test systems and synthetic data. Only test systems you own or have written permission to test. See [SECURITY.md](SECURITY.md).

## Start here
| I want to… | Go to |
|---|---|
| Apply the book at work (no coding) | [`templates/`](templates/) |
| See attacks and defenses in action | [`labs/`](labs/) — start with Lab 01 |
| Understand the maths behind a chapter | [`primers/`](primers/) |
| Find tools mentioned in the book | [`resources/tools.md`](resources/tools.md) |
| Find resources for one chapter | [`chapters/`](chapters/) |

## Labs
| Lab | Chapters | Level | Status |
|---|---|---|---|
| [Evasion on a simple classifier](labs/01-evasion-basics/) | 2 | Beginner | ✅ Ready |
| [Data poisoning](labs/02-data-poisoning/) | 2, 6 | Beginner | 🔲 Planned |
| [Adversarial training](labs/03-adversarial-training/) | 5 | Intermediate | ✅ Ready |
| [Feature squeezing](labs/04-feature-squeezing/) | 6 | Intermediate | ✅ Ready |
| [Prompt injection and layered defenses](labs/07-prompt-injection-layered-defenses/) | 2, 6 | Beginner | 🔲 Planned |
| [Automated LLM scanning](labs/05-automated-llm-scanning/) | 8 | Intermediate | 🔲 Planned |
| [Certified robustness](labs/06-certified-robustness/) | 9 | Advanced | 🔲 Planned |

## Templates and checklists
| Resource | Chapters | Status |
|---|---|---|
| [AI threat-modeling worksheet](templates/threat-modeling/ai-threat-modeling-worksheet.md) | 3 | 🟡 Draft |
| [AI threat-model canvas (six questions)](templates/threat-modeling/ai-threat-model-canvas.md) | 4 | 🟡 Draft |
| [Red-team rules of engagement](templates/red-teaming/red-team-rules-of-engagement.md) | 3, 8 | 🟡 Draft |
| [Red-team scenario library (mapped to MITRE ATLAS and OWASP)](templates/red-teaming/red-team-scenario-library.md) | 8 | 🟡 Draft |
| [Red-team report template with severity criteria](templates/red-teaming/red-team-report-template.md) | 8 | 🟡 Draft |
| [Defensive AI metrics scorecard](templates/governance/defensive-ai-metrics-scorecard.md) | 3 | 🟡 Draft |
| [AI security roles and responsibilities (RACI)](templates/governance/ai-security-raci.md) | 11 | 🟡 Draft |
| [Three-tier AI security skills framework and training plan](templates/governance/ai-security-skills-framework.md) | 11 | 🟡 Draft |
| [Defensive AI maturity self-assessment](templates/governance/defensive-ai-maturity-assessment.md) | 12 | 🟡 Draft |
| [AI assurance case template](templates/governance/ai-assurance-case-template.md) | 9 | 🟡 Draft |
| [AI bill of materials (AI-BOM) template](templates/architecture/ai-bom-template.md) | 7 | 🟡 Draft |
| [Model intake checklist](templates/architecture/model-intake-checklist.md) | 7 | 🟡 Draft |
| [Agent permission design worksheet](templates/architecture/agent-permission-worksheet.md) | 7 | 🟡 Draft |
| [Security-by-design checklist](templates/architecture/security-by-design-checklist.md) | 7 | 🟡 Draft |
| [Guardrail selection checklist](templates/guardrails-and-rag/guardrail-selection-checklist.md) | 6 | 🟡 Draft |
| [RAG security checklist](templates/guardrails-and-rag/rag-security-checklist.md) | 6 | 🟡 Draft |
| [AI threat intelligence checklist](templates/operations/ai-threat-intel-checklist.md) | 10 | 🟡 Draft |
| [AI detection use cases](templates/operations/ai-detection-use-cases.md) | 10 | 🟡 Draft |
| [AI incident response playbooks (incl. 'helpful agent' tabletop)](templates/operations/ai-incident-playbooks.md) | 10, 11 | 🟡 Draft |
| [Deepfake and AI-enabled fraud verification checklist](templates/operations/deepfake-verification-checklist.md) | 11 | 🟡 Draft |

## Primers
| Primer | Chapters | Status |
|---|---|---|
| [Perturbation budgets and Lp norms](primers/perturbation-budgets-and-lp-norms.md) | 4 | 🟡 Draft |
| [FGSM, PGD and min-max optimization](primers/fgsm-pgd-and-min-max.md) | 2, 5 | 🟡 Draft |
| [Formal verification, IBP and randomized smoothing](primers/formal-verification-ibp-randomized-smoothing.md) | 9 | 🟡 Draft |

## Resources
- [Tools list](resources/tools.md) — Appendix A, Chapters 2 and 5–9
- [Case study sources](resources/case-studies.md) — Appendix E
- [Framework mappings](resources/framework-mappings.md) — Appendix B (NIST AI 100-2, OWASP LLM & Agentic Top 10, MITRE ATLAS)
- [Reading list](resources/reading-list.md) — Chapter 12

## Running the code
1. Set up Python: [environment/README.md](environment/README.md)
2. Start with [labs/01-evasion-basics](labs/01-evasion-basics/) using `--quick`
3. Curious how the code evolved? See [CODE-ERRATA.md](CODE-ERRATA.md) for corrections made since the draft manuscript

## Repository conventions
- **Templates** are Markdown first, so they render on GitHub and can be copied into Word, Confluence or a ticketing tool. Editable `.docx`/`.xlsx` versions sit beside them where useful.
- **Labs** run in a browser notebook (no installation) or a container. Each lab has a `README.md` with goals, steps, expected results and a "what this means for defenders" section that ties back to the book.
- **Status:** 🔲 Planned · 🟡 Draft · ✅ Ready

## Errata and feedback
Open an issue using the templates in `.github/ISSUE_TEMPLATE/`. Please report security problems privately as described in [SECURITY.md](SECURITY.md).

## License
Released under the MIT License. See [LICENSE](LICENSE).
