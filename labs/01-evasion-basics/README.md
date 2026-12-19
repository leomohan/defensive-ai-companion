# Lab 01 — Evasion basics (FGSM and PGD)
**Book chapter:** 2 · **Level:** Beginner · **Status:** ✅ Code ready (untested by the publisher on GPU)
**Time:** 5 min CPU with `--quick`, about 10 min full · **GPU:** not required · **Libraries:** PyTorch, Foolbox

## Goal
See how a well-trained classifier collapses when inputs are changed by amounts too small for a person to notice.

## Steps
```bash
cd labs/01-evasion-basics
python fgsm_pytorch.py --quick        # trains a model, saves baseline_mnist.pt, prints accuracy vs eps
python foolbox_pgd_eval.py            # stronger PGD attack on the saved model
python fgsm_tensorflow.py             # optional, in the TensorFlow environment
```

## Expected results (approximate; they vary by run)
| eps (pixels 0–1) | Accuracy under FGSM |
|---|---|
| 0.00 | ~98–99% |
| 0.10 | falls sharply |
| 0.30 | very low |

PGD drives accuracy lower than FGSM at the same eps, because it searches harder.

## What this means for defenders
High accuracy on normal data says nothing about accuracy under attack (Chapter 4, section 4.3). Measure both.

## Safety
Uses the public MNIST dataset only. See [SECURITY.md](../../SECURITY.md).
