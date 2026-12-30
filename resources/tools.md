# Tools for Defensive AI
Maintained list supporting Appendix A and Chapters 2, 5, 6, 7, 8 and 9.

A listing is not an endorsement. Test any tool against your own systems, with written permission, before relying on it. Licenses are summaries; read the license itself before commercial use.

## Adversarial robustness libraries (Chapters 2, 5, 8)
| Tool | What it does | Maintainer | License | Link |
|---|---|---|---|---|
| Adversarial Robustness Toolbox (ART) | Attacks, defenses and robustness metrics for many model types | Trusted-AI (originally IBM; LF AI & Data) | MIT | https://github.com/Trusted-AI/adversarial-robustness-toolbox |
| Foolbox | Fast adversarial attacks for PyTorch, TensorFlow and JAX. Last PyPI release March 2024 | Bethge Lab | MIT | https://github.com/bethgelab/foolbox |
| torchattacks | Adversarial attacks for PyTorch. Last PyPI release October 2023 | Harry Kim | MIT | https://github.com/Harry24k/adversarial-attacks-pytorch |
| TextAttack | Adversarial attacks and data augmentation for text models | QData Lab | MIT | https://github.com/QData/TextAttack |

## Guardrails and input sanitization: open source (Chapter 6)
| Tool | What it does | Maintainer | License | Link |
|---|---|---|---|---|
| NeMo Guardrails | Programmable rails on input, dialog, retrieval, execution and output | NVIDIA | Apache-2.0 | https://github.com/NVIDIA-NeMo/Guardrails |
| Guardrails AI | Validators that check and correct LLM inputs and outputs | Guardrails AI | Apache-2.0 | https://github.com/guardrails-ai/guardrails |
| LlamaFirewall | Framework for screening LLM and agent inputs, outputs and actions; works with Prompt Guard models | Meta (Purple Llama) | Code MIT; models under Llama community licenses | https://github.com/meta-llama/PurpleLlama/tree/main/LlamaFirewall |
| Presidio | Finds and masks personal data in text and images before it reaches a model | Presidio project (originally Microsoft) | MIT | https://github.com/data-privacy-stack/presidio |

LLM Guard (Protect AI), often recommended in older articles, was archived in July 2026 and is read-only. Avoid it for new projects.

## Guardrails: cloud services (Chapter 6)
| Service | What it does | Provider | License | Link |
|---|---|---|---|---|
| Amazon Bedrock Guardrails | Configurable safeguards; the ApplyGuardrail API also covers models hosted elsewhere | AWS | Commercial | https://aws.amazon.com/bedrock/guardrails/ |
| Prompt Shields (Azure AI Content Safety) | Detects attacks in user prompts and in documents | Microsoft | Commercial | https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/jailbreak-detection |
| Model Armor | Screens prompts and responses for injection, sensitive data, malicious URLs and files; works with any LLM | Google Cloud | Commercial | https://cloud.google.com/security/products/model-armor |

## Scanning and red teaming: open source (Chapters 6, 8)
| Tool | What it does | Maintainer | License | Link |
|---|---|---|---|---|
| Garak | LLM vulnerability scanner with libraries of probes | NVIDIA | Apache-2.0 | https://github.com/NVIDIA/garak |
| PyRIT | Framework for orchestrated, multi-turn AI red teaming | Microsoft | MIT | https://github.com/microsoft/PyRIT |
| Promptfoo | LLM application testing and red teaming in development pipelines | Promptfoo (now part of OpenAI) | MIT | https://github.com/promptfoo/promptfoo |

## AI red teaming and runtime protection: commercial (Chapters 6, 8)
Listed alphabetically. Ownership in this market changes often.

| Platform | What it covers | Vendor | Link |
|---|---|---|---|
| Cisco AI Defense | Algorithmic red teaming of models and applications; runtime guardrails | Cisco | https://www.cisco.com/site/us/en/products/security/ai-defense/index.html |
| HiddenLayer | Attack simulation, model scanning, runtime security | HiddenLayer | https://hiddenlayer.com/ |
| Lakera | AI red teaming; runtime protection for AI applications and agents | Check Point | https://www.lakera.ai/ |
| Mindgard | Automated AI red teaming and expert services | Mindgard | https://mindgard.ai/ |
| Prisma AIRS | AI red teaming, model scanning, runtime security | Palo Alto Networks (includes the former Protect AI) | https://www.paloaltonetworks.com/prisma/prisma-ai-runtime-security |

## Model and supply-chain scanners (Chapter 7)
| Tool | What it does | Maintainer | License | Link |
|---|---|---|---|---|
| ModelScan | Scans model files for unsafe code | Protect AI (Palo Alto Networks) | Apache-2.0 | https://github.com/protectai/modelscan |
| Picklescan | Detects suspicious actions in Python pickle files | Matthieu Maitre | MIT | https://github.com/mmaitre314/picklescan |

## Verification and certification (Chapter 9)
| Tool | What it does | Maintainer | License | Link |
|---|---|---|---|---|
| α,β-CROWN | Neural network verifier based on bound propagation | Verified Intelligence | BSD-3-Clause | https://github.com/Verified-Intelligence/alpha-beta-CROWN |
| Randomized smoothing (reference code) | Code for the Cohen et al. (2019) paper; not maintained | Locus Lab | No license file; ask the authors before reuse | https://github.com/locuslab/smoothing |
| VNN-COMP | Annual competition comparing verification tools; use it to find current ones | Competition organizers | — | https://sites.google.com/view/vnn2025 |

_Last reviewed: December 2026. Suggest corrections through an issue._
