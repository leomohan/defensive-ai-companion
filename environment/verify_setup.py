#!/usr/bin/env python3
"""Check that the lab environment is ready. Run: python environment/verify_setup.py"""
import importlib

ok = True
for name in ["torch", "torchvision", "numpy", "art", "foolbox", "torchattacks", "matplotlib"]:
    try:
        mod = importlib.import_module(name)
        print(f"  OK   {name:<13} {getattr(mod, '__version__', '')}")
    except Exception as exc:  # noqa: BLE001
        ok = False
        print(f"  MISSING {name:<10} ({exc.__class__.__name__}: {exc})")

try:
    import torch
    print(f"\n  PyTorch {torch.__version__} (note: __version__ has two underscores each side)")
    print(f"  CUDA available: {torch.cuda.is_available()}")
except ImportError:
    pass

print("\nAll set!" if ok else "\nInstall the missing packages: pip install -r environment/requirements.txt")
