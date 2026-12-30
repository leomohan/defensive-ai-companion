# Reading list (Chapter 12)

Curated reading on the frontiers covered in Chapter 12. Each entry has a one-line reason to read it. Start with the first item in each section if you are short of time.

_Last reviewed: December 2026. Suggest additions through an issue._

## Securing autonomous and multi-agent systems (section 12.2)
| Reading | Type | Why read it |
|---|---|---|
| [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/) | Framework | The common vocabulary for agent risks used throughout the book |
| [Design Patterns for Securing LLM Agents against Prompt Injections](https://arxiv.org/abs/2506.08837) (Beurer-Kellner et al., 2025) | Paper | Practical architecture patterns, with their security and usefulness trade-offs |
| [Defeating Prompt Injections by Design (CaMeL)](https://arxiv.org/abs/2503.18813) (Google DeepMind, 2025) | Paper | Data-flow controls around the model instead of filters inside it |
| [MCP security best practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices) | Guidance | Attacks and mitigations specific to the Model Context Protocol |
| [Software and AI Agent Identity and Authorization](https://csrc.nist.gov/pubs/other/2026/02/05/accelerating-the-adoption-of-software-and-ai-agent/ipd) (NIST NCCoE concept paper, 2026) | Draft guidance | Applying existing identity standards to agents |
| [AI Agent Standards Initiative](https://www.nist.gov/artificial-intelligence/ai-agent-standards-initiative) (NIST) | Program page | Where to follow agent standards as they develop |

## AI versus AI (section 12.3)
| Reading | Type | Why read it |
|---|---|---|
| [DARPA AI Cyber Challenge](https://aicyberchallenge.com/) | Results | What autonomous systems achieved in finding and patching vulnerabilities |
| [Disrupting an AI-orchestrated espionage campaign](https://www.anthropic.com/news/disrupting-AI-espionage) (Anthropic, 2025) | Incident report | The attacker's side of machine-speed operations |

## Privacy-preserving and collaborative defense (section 12.4)
| Reading | Type | Why read it |
|---|---|---|
| [Guidelines for Evaluating Differential Privacy Guarantees, SP 800-226](https://csrc.nist.gov/pubs/sp/800/226/final) (NIST, 2025) | Guidance | How to judge a differential privacy claim, written for non-specialists too |
| [How To Backdoor Federated Learning](https://arxiv.org/abs/1807.00459) (Bagdasaryan et al., 2018) | Paper | Why one malicious participant can poison a shared model |

## Synthetic data (section 12.5)
| Reading | Type | Why read it |
|---|---|---|
| [Synthetic Data – Anonymisation Groundhog Day](https://arxiv.org/abs/2011.07018) (Stadler et al., 2020) | Paper | Evidence that synthetic data is not automatically private |

## Cyber-physical and edge AI (section 12.6)
| Reading | Type | Why read it |
|---|---|---|
| [Principles for the Secure Integration of AI in Operational Technology](https://www.cyber.gov.au/sites/default/files/2025-12/principles-for-the-secure-integration-of-artificial-intelligence-in-operational-technology.pdf) (CISA, ASD's ACSC and partners, 2025) | Guidance (PDF) | Four principles for operators of critical infrastructure |
| [Jailbreaking LLM-Controlled Robots](https://arxiv.org/abs/2410.13691) (Robey et al., 2024) | Paper | Jailbreaks with physical consequences |
| [Robust Physical-World Attacks](https://arxiv.org/abs/1707.08945) (Eykholt et al., 2017) | Paper | The road-sign study discussed in Chapter 2 |

## Quantum computing (section 12.7)
| Reading | Type | Why read it |
|---|---|---|
| [Post-quantum standards FIPS 203, 204 and 205](https://csrc.nist.gov/news/2024/postquantum-cryptography-fips-approved) (NIST, 2024) | Standards | The starting point for migration planning |
| [Quantum Adversarial Machine Learning](https://arxiv.org/abs/2001.00030) (Lu, Duan and Deng, 2019) | Paper | Shows that quantum classifiers have adversarial examples too |

## Provenance and deepfakes (section 12.8)
| Reading | Type | Why read it |
|---|---|---|
| [Content Credentials: Strengthening Multimedia Integrity in the Generative AI Era](https://www.cyber.gov.au/publication/content-credentials-strengthening-multimedia-integrity-in-the-generative-ai-era) (NSA, ASD's ACSC and partners, 2025) | Guidance | A short, practical introduction for organizations |
| [Reducing Risks Posed by Synthetic Content](https://nist.gov/publications/reducing-risks-posed-synthetic-content-overview-technical-approaches-digital-content) (NIST) | Report | Survey of provenance, labeling, watermarking and detection |
| [C2PA specifications](https://spec.c2pa.org/specifications/) | Standard | The technical standard behind Content Credentials |
| [Watermarks in the Sand](https://arxiv.org/abs/2311.04378) (Zhang et al., 2023) | Paper | Why determined attackers can remove watermarks |

## Open questions (section 12.9)
| Reading | Type | Why read it |
|---|---|---|
| [The Attacker Moves Second](https://arxiv.org/abs/2510.09023) (Nasr et al., 2025) | Paper | Can prompt injection be solved? Adaptive attacks bypassed 12 recent defenses |
| [AgentDojo](https://arxiv.org/abs/2406.13352) (Debenedetti et al., 2024) | Paper and benchmark | How do we measure AI security? A dynamic test environment for agents |
| [Certified Adversarial Robustness via Randomized Smoothing](https://arxiv.org/abs/1902.02918) (Cohen et al., 2019) | Paper | Can guarantees scale? The basis for the planned Lab 06 |
| [Sleeper Agents](https://arxiv.org/abs/2401.05566) (Hubinger et al., 2024) | Paper | What have models learned? Backdoors that survive safety training |
| [Mechanistic Interpretability for AI Safety: A Review](https://arxiv.org/abs/2404.14082) (Bereska and Gavves, 2024) | Review paper | What looking inside models can and cannot tell us |
