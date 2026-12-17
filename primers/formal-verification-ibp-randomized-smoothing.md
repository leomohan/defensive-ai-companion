# Primer: Formal verification, interval bound propagation and randomized smoothing
**Book chapters:** 9 · **Status:** 🟡 Draft · **Level:** Advanced · **Time:** 40 minutes

Chapter 9 explains in words how a model's robustness can be *proven* instead of merely tested. This primer shows how the main techniques work. Read the *Lp norms* primer first.

## 1. What is being proven
Let f be a model that maps an input to a class. A **robustness certificate** for an input x with budget ε is a proof that:

> for every x′ with ‖x′ − x‖ ≤ ε, f(x′) = f(x)

A test checks some x′. A certificate covers *all* of them, which is infinitely many. A certificate is only as broad as its stated threat (the norm and ε).

## 2. Formal verification
The network is a composition of simple operations: linear layers (multiply and add) and activation functions such as **ReLU**, ReLU(z) = max(0, z). Verification asks: *can any input in the allowed region produce a wrong output?*

Three families of method:
- **Solver-based (SMT, MILP).** Encode the network and the question as logical or integer-programming constraints. A solver then searches exhaustively. ReLU is "piecewise linear," so each ReLU is either off (output 0) or on (output z); the solver explores these cases. **Exact, but the number of cases grows exponentially** with the number of ReLUs, so it is limited to small or medium networks.
- **Relaxation methods.** Replace the awkward ReLU with a simpler shape that contains it, giving an easier problem whose answer is *conservative*: it may fail to prove something that is true, but it never proves something false.
- **Abstract interpretation.** Push a whole *set* of inputs through the network using simple shapes (intervals, boxes, zonotopes) and bound the outputs.

## 3. Interval bound propagation (IBP)
IBP is the simplest abstract method. Each value is replaced by an **interval** [lower, upper].

**Through a linear layer** y = w·x + b with each xᵢ in [lᵢ, uᵢ]:
- For each weight wᵢ ≥ 0, the term wᵢxᵢ ranges over [wᵢlᵢ, wᵢuᵢ].
- For each weight wᵢ < 0, it ranges over [wᵢuᵢ, wᵢlᵢ] (the bounds swap).
- Add up the lower bounds and the upper bounds, then add b.

**Through ReLU:** [l, u] becomes [max(0, l), max(0, u)].

**Worked example.** One neuron: y = 2·x₁ − 3·x₂ + 1, with x₁ ∈ [0.9, 1.1] and x₂ ∈ [1.9, 2.1].
- 2·x₁ ranges over [1.8, 2.2].
- −3·x₂ ranges over [−6.3, −5.7].
- Sum plus 1: lower = 1.8 − 6.3 + 1 = **−3.5**; upper = 2.2 − 5.7 + 1 = **−2.5**.
- After ReLU: [0, 0]. The neuron is certainly "off" for every input in the region.

**Certifying a decision.** After the last layer you have an interval for each class score. If the *lowest* possible score for the predicted class is higher than the *highest* possible score of every other class, the decision is certified.

**Strengths and weakness.** IBP is very fast, one extra pass, and can be used *in training* to make a model easier to certify. But intervals ignore relationships between values, so bounds become loose in deep networks, and it may fail to certify models that are in fact robust.

## 4. Randomized smoothing
Instead of analysing the network, build a new classifier **g** from any base classifier f:

> g(x) = the class that f returns most often when random noise is added to x

The noise is typically Gaussian: x + η, with η ~ N(0, σ²I).

Cohen, Rosenfeld and Kolter (2019) proved a certificate for g under the **L2** norm. If the top class has probability p_A and the runner-up has at most p_B under noise, then g's answer cannot change for any perturbation with

> ‖δ‖₂ < (σ / 2) · ( Φ⁻¹(p_A) − Φ⁻¹(p_B) )

where Φ⁻¹ is the inverse of the standard normal cumulative distribution. In the common simplified case, p_B = 1 − p_A, the radius becomes **σ · Φ⁻¹(p_A)**.

**How it is used in practice.**
1. Sample N noisy copies of x and count the classes returned by f.
2. Compute a *lower confidence bound* on p_A from the counts (so the certificate holds with high probability, for example 99.9%).
3. If that bound is above 0.5, report the class and the radius; otherwise abstain.

**Intuition.** More noise (larger σ) gives larger certified radii but lowers accuracy, because f must classify heavily corrupted inputs. A confident majority (p_A near 1) yields a bigger radius.

**Strengths and weakness.** It works with any model, including very large ones, and needs no access to internals. The cost is many model calls per prediction, some loss of accuracy, and a guarantee that is *probabilistic* and specific to the L2 norm.

## 5. Comparing the approaches
| | Exact verification (solvers) | IBP and relaxations | Randomized smoothing |
|---|---|---|---|
| Guarantee | Exact | Conservative (sound, may be loose) | Probabilistic, L2 |
| Scale | Small–medium networks | Medium networks | Large networks |
| Needs model internals | Yes | Yes | No |
| Typical cost | Very high | Low | High (many queries) |
| Can be built into training | Not usually | Yes | Yes (noise-augmented training) |

## 6. Reading certified numbers correctly
- **Certified accuracy** at radius ε is the fraction of test inputs that are both classified correctly *and* certified at ε. It is **not comparable with standard accuracy**, and it is normally lower. Compare certified figures only with other certified figures, at the same norm and radius.
- A certificate says nothing about threats outside its stated norm and radius.
- A certificate applies to **one model version**. Re-certify after retraining or fine-tuning.

## 7. Why this does not yet reach LLMs
Language inputs are discrete, not smooth numbers, so ε-balls are hard to define; prompt injection is not a small modification of a valid input; and the models are enormous. This is why the book recommends proving properties of the *controls around* the model (permissions, data-flow rules, hard limits) instead.

## 8. Check your understanding
1. For y = x₁ + x₂ with x₁ ∈ [0, 1] and x₂ ∈ [2, 3], what interval does IBP give for y? *(Answer: [2, 4].)*
2. In randomized smoothing, what happens to the certified radius if σ doubles and p_A stays the same? *(It doubles, but p_A will usually fall in practice.)*
3. Why can an IBP-certified model be robust but not certified?
4. Why is certified accuracy at ε = 0.5 not comparable to clean accuracy?

## 9. Further reading
- Gowal et al. (2018), *On the Effectiveness of Interval Bound Propagation for Training Verifiably Robust Models* — https://arxiv.org/abs/1810.12715
- Cohen, Rosenfeld and Kolter (2019), *Certified Adversarial Robustness via Randomized Smoothing* — https://arxiv.org/abs/1902.02918
- ISO/IEC TR 24029-2, *Robustness of neural networks — Methodology for the use of formal methods* — https://www.iso.org/standard/79804.html
- VNN-COMP, the annual verification competition — https://sites.google.com/view/vnn2025 *(check for the current year)*

## 10. Lab
The certified robustness lab in `labs/06-certified-robustness/` compares an ordinary model with a smoothed one. *(Status: planned.)*
