#!/usr/bin/env python3
"""
Lab 03 - Adversarial training (Madry-style PGD) vs. standard training on MNIST.
Book: Chapter 5. Primer: primers/fgsm-pgd-and-min-max.md

Trains two identical models, one normally and one on PGD examples, then
compares clean accuracy and accuracy under a PGD attack.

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
from dai_common import SimpleCNN, evaluate, get_device, get_loaders, set_seed  # noqa: E402

# MNIST convention: eps = 0.3 (pixels in [0, 1]), step 0.01, 40 steps (Madry et al., 2017).
# The original used alpha = 2/255 with 10 steps, which can only move each pixel ~0.08,
# far short of the 0.3 budget. That made both the training and the evaluation attacks weak.
EPS, ALPHA = 0.3, 0.01


def train(model, loader, device, epochs, adversarial, steps):
    opt = torch.optim.Adam(model.parameters(), lr=1e-3)
    atk = torchattacks.PGD(model, eps=EPS, alpha=ALPHA, steps=steps, random_start=True) if adversarial else None
    for epoch in range(1, epochs + 1):
        running, n = 0.0, 0
        for x, y in loader:
            x, y = x.to(device), y.to(device)
            if atk is not None:
                model.eval()                 # craft the attack with dropout OFF ...
                x = atk(x, y)
                model.train()                # ... then train with dropout ON
            else:
                model.train()
            loss = F.cross_entropy(model(x), y)
            opt.zero_grad()
            loss.backward()
            opt.step()
            running, n = running + loss.item(), n + 1
        print(f"  epoch {epoch}/{epochs}  mean loss {running / n:.4f}")


def main():
    ap = argparse.ArgumentParser(description="Lab 03: adversarial training on MNIST")
    ap.add_argument("--epochs", type=int, default=5)
    ap.add_argument("--quick", action="store_true", help="CPU-friendly demo: 10k images, 2 epochs, fewer steps")
    ap.add_argument("--data-dir", default="./data")
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()

    set_seed(args.seed)
    device = get_device()
    print(f"Using device: {device}")
    epochs = 2 if args.quick else args.epochs
    train_steps = 10 if args.quick else 40
    eval_batches = 4 if args.quick else None
    train_loader, test_loader = get_loaders(args.data_dir, train_limit=10_000 if args.quick else None)

    results = {}
    for name, adversarial in [("Standard", False), ("Adversarially trained", True)]:
        print(f"\n--- Training: {name} ---")
        set_seed(args.seed)
        model = SimpleCNN().to(device)
        train(model, train_loader, device, epochs, adversarial, train_steps)
        torch.save(model.state_dict(), f"{'adv' if adversarial else 'std'}_mnist.pt")
        # Evaluate with a FRESH, stronger attack against this specific model.
        eval_atk = torchattacks.PGD(model, eps=EPS, alpha=ALPHA, steps=40, random_start=True)
        results[name] = evaluate(model, test_loader, device, eval_atk, max_batches=eval_batches)

    print("\n{:<24}{:>10}{:>14}".format("Model", "Clean", "PGD eps=0.3"))
    for name, (clean, robust) in results.items():
        print(f"{name:<24}{clean:>9.2f}%{robust:>13.2f}%")
    print("\nExpect the standard model to collapse under PGD while the adversarially")
    print("trained one keeps much of its accuracy, at a small cost in clean accuracy.")


if __name__ == "__main__":
    main()
