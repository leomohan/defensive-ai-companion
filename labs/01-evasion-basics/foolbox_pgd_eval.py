#!/usr/bin/env python3
"""
Lab 01 (part 2) - Measure robustness with Foolbox's L-infinity PGD attack.
Run fgsm_pytorch.py first: this script loads the model it saves.

Companion code for "Defensive AI" by Mohan Krishnamurthy.
https://github.com/leomohan/defensive-ai-companion  (MIT License)
Educational use only: run on your own machine with the synthetic or public data provided.
"""
import argparse

import foolbox as fb
import torch

from fgsm_pytorch import SimpleCNN, get_loaders


def main():
    ap = argparse.ArgumentParser(description="Lab 01: robustness curve with Foolbox PGD")
    ap.add_argument("--model", default="baseline_mnist.pt")
    ap.add_argument("--n", type=int, default=500, help="number of test images")
    ap.add_argument("--data-dir", default="./data")
    args = ap.parse_args()

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    model = SimpleCNN().to(device)
    model.load_state_dict(torch.load(args.model, map_location=device))
    model.eval()

    _, test_loader = get_loaders(args.data_dir)
    images, labels = next(iter(test_loader))
    images, labels = images[: args.n].to(device), labels[: args.n].to(device)

    fmodel = fb.PyTorchModel(model, bounds=(0, 1))
    print(f"Clean accuracy: {100 * fb.utils.accuracy(fmodel, images, labels):.2f}%")

    # Foolbox 3: the budget is passed when the attack is CALLED, not to the constructor.
    # (The original passed eps= to LinfPGD(...), which raises a TypeError.)
    attack = fb.attacks.LinfPGD(steps=40, random_start=True)
    epsilons = [0.0, 0.05, 0.10, 0.20, 0.30]
    _, _, success = attack(fmodel, images, labels, epsilons=epsilons)
    robust_acc = 1.0 - success.float().mean(dim=-1)   # one value per epsilon

    print("\n  eps    robust accuracy (PGD-40)")
    for eps, acc in zip(epsilons, robust_acc.tolist()):
        print(f"  {eps:.2f}   {100 * acc:6.2f}%")


if __name__ == "__main__":
    main()
