# Code corrections: draft manuscript → companion repository
An early draft of the book included code in Appendices A, C and E. The published first edition contains no code: it all lives in this repository, with the corrections below.

| # | Where (draft) | Problem | Fix |
|---|---|---|---|
| 1 | App. E, Case 1 `evaluate_model` | Attacks generated inside `torch.no_grad()`, so gradients are unavailable and evaluation is wrong or fails | Attack runs outside `no_grad` (`labs/common/dai_common.py`) |
| 2 | App. E, Case 1 | PGD `alpha=2/255`, `steps=10` can move each pixel only ~0.08, far below `eps=0.3`: a weak attack that overstates robustness | `alpha=0.01`, 40 steps (Madry et al. convention) |
| 3 | App. E, Case 1 | Adversarial examples crafted with dropout active | Craft in `eval()` mode, train in `train()` mode |
| 4 | App. E, Case 2 | Baseline trained on the MNIST **test** set, then attacked on the same set (data leakage) | Trains on the training set |
| 5 | App. E, Case 2 | `exit()` used in a script; 16-level squeeze too gentle to show the effect reliably | Removed; 1-bit default with `--bits` option; adds detector and adaptive-attack demo |
| 6 | App. A, Foolbox | `LinfPGD(steps=20, eps=8/255)`: Foolbox 3 does not accept `eps` in the constructor (TypeError) | Budget passed via `epsilons=` at call time |
| 7 | App. A, ART | PGD with `norm=2, eps=0.3` is inconsistent with the L∞ budget used elsewhere; no `clip_values`; undefined `nb_epochs`; manual loop | L∞ PGD, `clip_values=(0,1)`, ART `AdversarialTrainer` |
| 8 | App. A, PyTorch FGSM | Used `.grad.data` and in-place `requires_grad` on the original tensor; no `model.eval()` | `torch.autograd.grad` on a detached copy, eval mode |
| 9 | App. A, TensorFlow FGSM | `tape.watch()` on a NumPy array fails; loss assumed logits without saying so | Converts to tensor; model outputs logits explicitly |
| 10 | App. A, CleverHans | Library effectively unmaintained; commented-out example | Removed; ART/Foolbox used instead |
| 11 | App. C | `conda install tensorflow-gpu` (discontinued package); `-c pytorch` conda channel (deprecated 2024); verification printed `torch.**version**` (formatting error) | pip-based install, `environment/` folder, `verify_setup.py` |
| 12 | App. C | Docker image run as root with `--allow-root`; pinned old base image | Non-root user, current slim image, CPU default with GPU instructions |

Found another problem? Open an issue with the errata template.
