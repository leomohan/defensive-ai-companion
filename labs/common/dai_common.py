"""
Shared helpers for the Defensive AI labs: model, data loaders, training, evaluation.

Companion code for "Defensive AI" by Mohan Krishnamurthy.
https://github.com/leomohan/defensive-ai-companion  (MIT License)
Educational use only: run on your own machine with the public data provided.
"""
import random

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F
from torch.utils.data import DataLoader, Subset
from torchvision import datasets, transforms


class SimpleCNN(nn.Module):
    """Small MNIST classifier used across the labs."""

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


def set_seed(seed=0):
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


def get_device():
    return torch.device("cuda" if torch.cuda.is_available() else "cpu")


def get_loaders(data_dir="./data", batch_size=128, train_limit=None, test_batch=256):
    tf = transforms.ToTensor()  # pixels in [0, 1]; eps values are in pixel units
    train = datasets.MNIST(data_dir, train=True, download=True, transform=tf)
    test = datasets.MNIST(data_dir, train=False, download=True, transform=tf)
    if train_limit:
        train = Subset(train, range(train_limit))
    return (DataLoader(train, batch_size=batch_size, shuffle=True),
            DataLoader(test, batch_size=test_batch, shuffle=False))


def evaluate(model, loader, device, attack=None, max_batches=None):
    """Return (clean_acc, robust_acc). robust_acc is None if no attack is given.

    The attack runs OUTSIDE torch.no_grad(): attacks need gradients.
    (The original book code generated attacks inside no_grad, which fails.)
    """
    model.eval()
    clean = robust = total = 0
    for b, (x, y) in enumerate(loader):
        if max_batches is not None and b >= max_batches:
            break
        x, y = x.to(device), y.to(device)
        with torch.no_grad():
            clean += (model(x).argmax(1) == y).sum().item()
        if attack is not None:
            x_adv = attack(x, y)
            with torch.no_grad():
                robust += (model(x_adv).argmax(1) == y).sum().item()
        total += y.size(0)
    return 100.0 * clean / total, (100.0 * robust / total if attack is not None else None)
