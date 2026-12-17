# Primer: FGSM, PGD and min-max optimization
**Book chapters:** 2, 5 · **Status:** 🟡 Draft · **Level:** Intermediate · **Time:** 30 minutes

Chapter 5 explains adversarial training as "vaccinating" a model. This primer shows the mathematics behind it. Read the *Lp norms* primer first.

## 1. What training minimizes
A model has parameters **θ** (its learned numbers). Given an input **x** with correct label **y**, a **loss function** L(θ, x, y) measures how wrong the model is: small when it is right, large when it is wrong. Ordinary training adjusts θ to make the *average* loss over the training data small:

> minimize over θ: average of L(θ, x, y)

## 2. How an attacker uses the loss
To fool the model, the attacker looks for a perturbation **δ** that makes the loss as *large* as possible, while staying within the budget (‖δ‖ ≤ ε, see the Lp primer):

> maximize over δ with ‖δ‖ ≤ ε: L(θ, x + δ, y)

The **gradient** of the loss with respect to the input, written ∇ₓL, points in the direction in which a small change to x increases the loss fastest. Attacks follow it.

## 3. FGSM: the Fast Gradient Sign Method
Goodfellow, Shlens and Szegedy (2014). One step:

> x′ = x + ε · sign(∇ₓ L(θ, x, y))

- sign(·) gives +1, −1 or 0 for each entry, so every feature moves by exactly ε in the harmful direction.
- That keeps the change within the L∞ budget ε.
- It needs **one** gradient calculation, so it is fast but relatively weak.

**Tiny example.** Suppose the gradient for three features is (0.7, −0.1, 0.0) and ε = 0.03. The signs are (+1, −1, 0), so the change is δ = (+0.03, −0.03, 0). Feature 3 is unchanged because the loss does not respond to it.

## 4. PGD: Projected Gradient Descent
Madry et al. (2017). PGD takes several smaller steps and corrects after each one:

> x⁽ᵗ⁺¹⁾ = Project( x⁽ᵗ⁾ + α · sign(∇ₓ L(θ, x⁽ᵗ⁾, y)) )

- α is the step size (smaller than ε); t counts the steps.
- **Project** pulls the result back inside the allowed region: every feature must stay within ±ε of the original x, and within valid ranges (for example 0–255 for pixels).
- A common version starts from a small random point inside the region, runs 10–40 steps, and may restart several times.
- PGD is much stronger than FGSM and is the standard "first-order" attack used to test robustness. (The name is somewhat confusing: the loss is *increased*, so strictly it is projected gradient *ascent*.)

## 5. Adversarial training as min-max
Madry et al. framed robust training as a two-player contest:

> minimize over θ [ average over training data of ( maximize over ‖δ‖ ≤ ε of L(θ, x + δ, y) ) ]

- The **inner maximization** is the attacker finding the worst case (approximated by PGD).
- The **outer minimization** is the learner updating θ so that even the worst case has low loss.

In practice, each training step is:
1. Take a batch of training examples.
2. Run PGD against the *current* model to produce adversarial versions.
3. Compute the loss on those adversarial versions (often mixed with clean ones).
4. Update θ to reduce that loss.
5. Repeat for the next batch.

**Cost.** If PGD uses K steps, each training step costs roughly K + 1 times as much as standard training. That is why the book lists cost as the first limitation.

## 6. Why adversarial training is not a complete answer
- Robustness learned against one budget (say L∞ ≤ 8/255) does not automatically transfer to another (L2, or larger ε).
- Defences that appear to work because attackers cannot compute useful gradients ("gradient masking") can be bypassed by adaptive attacks (Athalye, Carlini and Wagner, 2018; Chapter 7).
- Robust models usually lose some accuracy on clean inputs.

## 7. Check your understanding
1. Why does FGSM use the *sign* of the gradient rather than the gradient itself? *(To use the full L∞ budget on every feature.)*
2. In PGD, what does the projection step guarantee? *(The perturbation never leaves the allowed region.)*
3. In the min-max formula, which part is the attacker and which is the defender?
4. If PGD uses 20 steps, roughly how much slower is adversarial training? *(About 21 times per step.)*

## 8. Further reading
- Goodfellow, Shlens and Szegedy (2014) — https://arxiv.org/abs/1412.6572
- Madry, Makelov, Schmidt, Tsipras and Vladu (2017) — https://arxiv.org/abs/1706.06083
- Carlini and Wagner (2017) — https://arxiv.org/abs/1608.04644
- Athalye, Carlini and Wagner (2018) — https://arxiv.org/abs/1802.00420

## 9. Lab
The adversarial training lab in `labs/03-adversarial-training/` applies these ideas to a small model. *(Status: planned.)*
