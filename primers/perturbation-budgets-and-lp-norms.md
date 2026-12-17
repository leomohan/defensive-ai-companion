# Primer: Perturbation budgets and Lp norms
**Book chapters:** 4 · **Status:** 🟡 Draft · **Level:** Intermediate · **Time:** 20 minutes

The book describes an attacker's *perturbation budget* in plain terms: how much can they change an input and still achieve their purpose? This primer gives the mathematical way researchers measure that change. You do not need it to use the book.

## 1. The setup
An input to a model is a list of numbers. For an image, each number is a pixel value; for a file or a transaction, it is a set of features. Write the original input as **x** and the attacker's modified input as **x′**. The **perturbation** is the difference:

> δ = x′ − x

A *perturbation budget* says how big δ is allowed to be. "Big" needs a definition. That is what a norm provides.

## 2. Three common measures (the Lp norms)
A norm turns a list of changes into one number, ‖δ‖.

| Norm | Name | What it measures | Plain meaning |
|---|---|---|---|
| **L∞** | "L-infinity" | The *largest* single change | No feature changes by more than ε. Every pixel may move a tiny amount, but none moves a lot |
| **L2** | Euclidean | The overall "length" of the change: square root of the sum of squared changes | Many small changes are allowed, but the total energy is limited |
| **L0** | "L-zero" | The *number* of features changed | At most k features may change, by any amount. Models attacks that alter a few pixels, a few bytes or a few fields |

Formulas, for a change vector δ with entries δ₁ … δₙ:

- ‖δ‖∞ = max over i of |δᵢ|
- ‖δ‖₂ = √(δ₁² + δ₂² + … + δₙ²)
- ‖δ‖₀ = number of i where δᵢ ≠ 0

The attacker's constraint is written **‖δ‖ ≤ ε**, where ε (epsilon) is the budget.

## 3. A worked example
Take a tiny "image" of four pixels: x = (100, 150, 200, 250). An attacker produces x′ = (102, 148, 200, 253).

δ = (+2, −2, 0, +3)

- L∞ = max(2, 2, 0, 3) = **3**
- L2 = √(4 + 4 + 0 + 9) = √17 ≈ **4.12**
- L0 = **3** (three pixels changed)

The same attack looks small or large depending on the norm. A change limited to ε = 3 under L∞ is allowed; one limited to L0 ≤ 2 is not.

## 4. Typical values used in research
| Setting | Common budget | Notes |
|---|---|---|
| Images, pixel values 0–255, L∞ | ε = 8/255 (about 3%) | Invisible to most people |
| Images, pixel values 0–1, L∞ | ε = 0.03 | Same idea, different scale |
| Images, L2 | ε = 0.5 (small images) | Depends strongly on image size |

These are conventions for *comparing research results*, not statements about real attackers.

## 5. Why the book prefers "functional constraints"
Lp norms are convenient mathematically, but real attackers face different limits:

- A malware file must **still run**.
- A phishing email must **still persuade a human**.
- A fraudulent transaction must **still move money**.
- Network traffic must **still be valid** for the protocol.

A small change in L2 may break a file; a large change in L2 may be harmless if it only adds unused bytes. So in security work, define the budget as *what the attacker can change while keeping the attack working*, and use Lp norms only where they are a reasonable stand-in (for example, images).

## 6. Related terms
- **Query budget:** how many times the attacker may call the model.
- **Threat model:** the attacker's goal, knowledge and capabilities (Chapter 4).
- **Certified radius:** the largest ε for which a model can be *proven* to give the same answer (see the verification primer).

## 7. Check your understanding
1. For x = (10, 20, 30) and x′ = (11, 20, 28), compute L∞, L2 and L0. *(Answers: 2, √5 ≈ 2.24, 2.)*
2. Which norm best describes an attacker who may change at most five fields in a record, by any amount? *(L0.)*
3. Why might an image attack with a tiny L2 budget still be impossible in the physical world?

## 8. Further reading
- Goodfellow, Shlens and Szegedy (2014), *Explaining and Harnessing Adversarial Examples* — https://arxiv.org/abs/1412.6572
- Carlini and Wagner (2017), *Towards Evaluating the Robustness of Neural Networks* — https://arxiv.org/abs/1608.04644
- NIST AI 100-2 E2025, *Adversarial Machine Learning: A Taxonomy and Terminology* — https://csrc.nist.gov/pubs/ai/100/2/e2025/final
