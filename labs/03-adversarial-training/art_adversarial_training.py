#!/usr/bin/env python3
"""
Lab 03 (alternative) - The same idea using IBM's Adversarial Robustness Toolbox (ART).
Shows ART's AdversarialTrainer, which handles the attack-then-train loop for you.

Companion code for "Defensive AI" by Mohan Krishnamurthy.
https://github.com/leomohan/defensive-ai-companion  (MIT License)
Educational use only: run on your own machine with the public data provided.
"""
import os
import sys

import numpy as np
import torch
import torch.nn as nn
from art.attacks.evasion import ProjectedGradientDescent
from art.defences.trainer import AdversarialTrainer
from art.estimators.classification import PyTorchClassifier

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "common"))
from dai_common import SimpleCNN, get_loaders, set_seed  # noqa: E402


def to_numpy(loader, limit):
    xs, ys = [], []
    for x, y in loader:
        xs.append(x.numpy())
        ys.append(y.numpy())
        if sum(len(a) for a in ys) >= limit:
            break
    return np.concatenate(xs)[:limit], np.concatenate(ys)[:limit]


def main():
    set_seed(0)
    train_loader, test_loader = get_loaders()
    x_train, y_train = to_numpy(train_loader, 10_000)
    x_test, y_test = to_numpy(test_loader, 1_000)

    model = SimpleCNN()
    classifier = PyTorchClassifier(
        model=model,
        loss=nn.CrossEntropyLoss(),
        optimizer=torch.optim.Adam(model.parameters(), lr=1e-3),
        input_shape=(1, 28, 28),
        nb_classes=10,
        clip_values=(0.0, 1.0),          # required so attacks keep pixels in range
    )

    # The original used norm=2 with eps=0.3: that is a tiny L2 budget for MNIST and
    # does not match the L-infinity eps=0.3 used everywhere else. Use L-infinity here.
    pgd = ProjectedGradientDescent(classifier, norm=np.inf, eps=0.3, eps_step=0.01,
                                   max_iter=20, num_random_init=1, batch_size=128)

    # ratio=0.5 trains on a 50/50 mix of clean and adversarial examples in each batch.
    trainer = AdversarialTrainer(classifier, attacks=pgd, ratio=0.5)
    trainer.fit(x_train, y_train, nb_epochs=3, batch_size=128)

    clean = (classifier.predict(x_test).argmax(1) == y_test).mean()
    x_adv = pgd.generate(x=x_test, y=y_test)
    robust = (classifier.predict(x_adv).argmax(1) == y_test).mean()
    print(f"Clean accuracy: {100 * clean:.2f}%   PGD (L-inf eps=0.3) accuracy: {100 * robust:.2f}%")


if __name__ == "__main__":
    main()
