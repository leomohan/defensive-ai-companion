#!/usr/bin/env python3
"""
Lab 04 - Feature squeezing (pixel quantization) as an input-sanitization defense.
Book: Chapter 6, section 6.1.

1. Trains a baseline model on the MNIST TRAINING set (the original trained on the
   test set and then attacked images from the same test set, which is data leakage).
2. Attacks test images with FGSM and with PGD.
3. Applies bit-depth reduction and reports how many attacks are undone.
4. Uses the change in prediction as a simple attack DETECTOR (Xu et al., 2018).
5. Shows that an attacker who knows about the squeezer can adapt (Chapter 6 caution).

Companion code for "Defensive AI" by Mohan Krishnamurthy.
https://github.com/leomohan/defensive-ai-companion  (MIT License)
Educational use only: run on your own machine with the public data provided.
"""
import argparse
import os
import sys

import torch
import torch.nn.functional as F
import torchattacks

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "common"))
from dai_common import SimpleCNN, get_device, get_loaders, set_seed  # noqa: E402


def squeeze(x, bits=1):
    """Reduce each pixel to 2**bits levels. bits=1 means pure black/white."""
    levels = 2 ** bits - 1
    return torch.round(x * levels) / levels


def train_baseline(device, data_dir, quick):
    train_loader, _ = get_loaders(data_dir, train_limit=10_000 if quick else None)
    model = SimpleCNN().to(device)
    opt = torch.optim.Adam(model.parameters(), lr=1e-3)
    for epoch in range(1 if quick else 2):
        model.train()
        for x, y in train_loader:
            x, y = x.to(device), y.to(device)
            loss = F.cross_entropy(model(x), y)
            opt.zero_grad()
            loss.backward()
            opt.step()
    model.eval()
    return model


class SqueezedModel(torch.nn.Module):
    """The squeezer and the model as one system, for the adaptive attack."""

    def __init__(self, model, bits):
        super().__init__()
        self.model, self.bits = model, bits

    def forward(self, x):
        # Straight-through estimator: forward uses the squeezed image, backward
        # passes gradients through unchanged. This is the BPDA trick that
        # Athalye, Carlini and Wagner (2018) used to break such defenses.
        return self.model(x + (squeeze(x, self.bits) - x).detach())


@torch.no_grad()
def predict(model, x):
    return model(x).argmax(1)


def main():
    ap = argparse.ArgumentParser(description="Lab 04: feature squeezing")
    ap.add_argument("--bits", type=int, default=1, help="bit depth after squeezing (1 works well for MNIST)")
    ap.add_argument("--n", type=int, default=1000, help="test images to attack")
    ap.add_argument("--quick", action="store_true")
    ap.add_argument("--data-dir", default="./data")
    args = ap.parse_args()

    set_seed(0)
    device = get_device()
    model = train_baseline(device, args.data_dir, args.quick)
    _, test_loader = get_loaders(args.data_dir, test_batch=args.n)
    x, y = next(iter(test_loader))
    x, y = x.to(device), y.to(device)

    # Moderate budgets: squeezing helps against small perturbations, not large ones.
    attacks = {
        "FGSM eps=0.1": torchattacks.FGSM(model, eps=0.1),
        "PGD  eps=0.1": torchattacks.PGD(model, eps=0.1, alpha=0.01, steps=20, random_start=True),
    }

    print(f"Clean accuracy:            {100 * (predict(model, x) == y).float().mean():.2f}%")
    print(f"Clean accuracy, squeezed:  {100 * (predict(model, squeeze(x, args.bits)) == y).float().mean():.2f}%\n")
    print("{:<14}{:>12}{:>16}{:>12}".format("Attack", "Accuracy", "After squeeze", "Detected"))
    for name, atk in attacks.items():
        x_adv = atk(x, y)
        p_adv = predict(model, x_adv)
        p_sq = predict(model, squeeze(x_adv, args.bits))
        detected = (p_adv != p_sq).float().mean()      # prediction changed after squeezing -> flag
        print(f"{name:<14}{100 * (p_adv == y).float().mean():>11.2f}%"
              f"{100 * (p_sq == y).float().mean():>15.2f}%{100 * detected:>11.2f}%")

    # False-positive rate of the detector on CLEAN images
    fp = (predict(model, x) != predict(model, squeeze(x, args.bits))).float().mean()
    print(f"\nDetector false-positive rate on clean images: {100 * fp:.2f}%")

    # Adaptive attacker who knows about the squeezer
    system = SqueezedModel(model, args.bits).eval()
    adaptive = torchattacks.PGD(system, eps=0.1, alpha=0.01, steps=40, random_start=True)
    x_ad = adaptive(x, y)
    print(f"Adaptive PGD (attacks squeezer + model): accuracy after squeeze "
          f"{100 * (predict(model, squeeze(x_ad, args.bits)) == y).float().mean():.2f}%")
    print("\nLesson (Chapter 6): squeezing raises the cost of naive attacks, but an attacker")
    print("who knows the defense can adapt. Treat it as one layer, never the only one.")


if __name__ == "__main__":
    main()
