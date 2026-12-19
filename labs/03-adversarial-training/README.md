# Lab 03 — Adversarial training
**Book chapter:** 5 · **Level:** Intermediate · **Status:** ✅ Code ready
**Time:** about 10 min CPU with `--quick`; full run is much faster on a GPU · **GPU:** recommended for the full run · **Libraries:** PyTorch, torchattacks; ART for the alternative script

## Goal
Compare a normally trained model with one trained on PGD examples (Madry et al., 2017).

## Steps
```bash
cd labs/03-adversarial-training
python adversarial_training.py --quick      # CPU-friendly demo
python adversarial_training.py              # full run: 60k images, 5 epochs, PGD-40
python art_adversarial_training.py          # same idea using IBM ART's AdversarialTrainer
```

## Expected results (approximate)
| Model | Clean | PGD eps=0.3 |
|---|---|---|
| Standard | ~99% | close to 0% |
| Adversarially trained | slightly lower | far higher than standard |

The `--quick` run trains briefly, so the robust model will be weaker than in published results.

## What this means for defenders
Robustness costs compute and a little clean accuracy (Chapter 5, section 5.4). It protects against the attacks you train for, not every attack.
