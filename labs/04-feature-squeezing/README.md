# Lab 04 — Feature squeezing as a defense and detector
**Book chapter:** 6 · **Level:** Intermediate · **Status:** ✅ Code ready
**Time:** about 3 min CPU with `--quick` · **GPU:** not required · **Libraries:** PyTorch, torchattacks

## Goal
Reduce input precision to undo small adversarial changes, use the change in prediction to detect attacks, and then see an adaptive attacker defeat it.

## Steps
```bash
cd labs/04-feature-squeezing
python feature_squeezing.py --quick
python feature_squeezing.py --bits 4    # try a gentler squeeze
```

## What you will see
1. Squeezing restores many predictions after FGSM and PGD at eps=0.1.
2. The detector flags many adversarial images, with a low false-positive rate on clean ones.
3. An **adaptive** PGD attack that includes the squeezer in its calculations brings accuracy back down.

## What this means for defenders
This is the Chapter 6 and Chapter 7 lesson in code: defenses that attackers can study and adapt to must never be the only layer.
