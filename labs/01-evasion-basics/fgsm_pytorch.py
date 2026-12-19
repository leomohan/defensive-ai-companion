#!/usr/bin/env python3
"""
Lab 01 - Evasion basics: the Fast Gradient Sign Method (FGSM) in plain PyTorch.
Book: Chapter 2. Primer: primers/fgsm-pgd-and-min-max.md

Trains a small MNIST classifier, then shows how accuracy collapses as the
FGSM budget eps grows. Saves the model for the other scripts in this lab.

Companion code for "Defensive AI" by Mohan Krishnamurthy.
https://github.com/leomohan/defensive-ai-companion  (MIT License)
Educational use only: run on your own machine with the synthetic or public data provided.
"""
import argparse
import random

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import DataLoader, Subset
from torchvision import datasets, transforms


class SimpleCNN(nn.Module):
    """Small MNIST classifier used across the labs (about 99% clean accuracy)."""

    def __init__(self):
        super().__init__()
        self.features = nn.Sequential(
            nn.Conv2d(1, 32, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
            nn.Conv2d(32, 64, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2),
        )
        self.classifier = nn.Sequential(
            nn.Flatten(), nn.Dropout(0.5),
            nn.Linear(64 * 7 * 7, 128), nn.ReLU(), nn.Linear(128, 10),
        )

    def forward(self, x):
        return self.classifier(self.features(x))


def set_seed(seed):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


def get_loaders(data_dir="./data", batch_size=128, train_limit=None):
    tf = transforms.ToTensor()  # pixels in [0, 1]; no mean/std normalization, so eps is in pixel units
    train = datasets.MNIST(data_dir, train=True, download=True, transform=tf)
    test = datasets.MNIST(data_dir, train=False, download=True, transform=tf)
    if train_limit:
        train = Subset(train, range(train_limit))
    return (DataLoader(train, batch_size=batch_size, shuffle=True),
            DataLoader(test, batch_size=500, shuffle=False))


def train(model, loader, device, epochs=1, lr=1e-3):
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    for epoch in range(1, epochs + 1):
        model.train()
        for x, y in loader:
            x, y = x.to(device), y.to(device)
            loss = F.cross_entropy(model(x), y)
            opt.zero_grad()
            loss.backward()
            opt.step()
        print(f"  epoch {epoch}/{epochs} done, last batch loss {loss.item():.4f}")


def fgsm(model, x, y, eps):
    """One FGSM step: x' = clip(x + eps * sign(grad_x loss), 0, 1)."""
    x = x.clone().detach().requires_grad_(True)      # work on a copy that tracks gradients
    loss = F.cross_entropy(model(x), y)
    (grad,) = torch.autograd.grad(loss, x)           # gradient w.r.t. the INPUT, not the weights
    return (x + eps * grad.sign()).clamp(0.0, 1.0).detach()


def accuracy(model, loader, device, eps=0.0, max_batches=None):
    model.eval()                                     # dropout off for attack and evaluation
    correct = total = 0
    for b, (x, y) in enumerate(loader):
        if max_batches is not None and b >= max_batches:
            break
        x, y = x.to(device), y.to(device)
        if eps > 0:
            x = fgsm(model, x, y, eps)               # needs gradients: outside torch.no_grad()
        with torch.no_grad():
            correct += (model(x).argmax(1) == y).sum().item()
        total += y.size(0)
    return 100.0 * correct / total


def main():
    ap = argparse.ArgumentParser(description="Lab 01: FGSM evasion on MNIST")
    ap.add_argument("--epochs", type=int, default=2)
    ap.add_argument("--quick", action="store_true", help="CPU-friendly: 10k training images, 1 epoch")
    ap.add_argument("--data-dir", default="./data")
    ap.add_argument("--save", default="baseline_mnist.pt")
    ap.add_argument("--seed", type=int, default=0)
    args = ap.parse_args()

    set_seed(args.seed)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")
    train_loader, test_loader = get_loaders(args.data_dir, train_limit=10_000 if args.quick else None)

    model = SimpleCNN().to(device)
    print("Training baseline model...")
    train(model, train_loader, device, epochs=1 if args.quick else args.epochs)
    torch.save(model.state_dict(), args.save)
    print(f"Saved model to {args.save}")

    print("\n  eps    accuracy under FGSM")
    for eps in [0.0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30]:
        acc = accuracy(model, test_loader, device, eps, max_batches=4 if args.quick else None)
        print(f"  {eps:.2f}   {acc:6.2f}%")
    print("\nAccuracy should fall steeply as eps grows: the model was never trained to resist this.")


if __name__ == "__main__":
    main()
