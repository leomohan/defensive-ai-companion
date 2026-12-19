# Setting up the lab environment

You need **Python 3.10–3.12**. A GPU is optional: every lab has a `--quick` mode that runs on a laptop CPU in a few minutes.

## Option 1 — pip and venv (simplest)
```bash
git clone https://github.com/leomohan/defensive-ai-companion.git
cd defensive-ai-companion
python -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r environment/requirements.txt
python environment/verify_setup.py
```
For a GPU, first install PyTorch with the command from https://pytorch.org/get-started/locally/, then run the `pip install -r` line.

## Option 2 — conda
```bash
cd environment
conda env create -f environment.yml
conda activate defensive-ai
python verify_setup.py
```

## Option 3 — Docker
```bash
docker build -t defensive-ai-lab -f environment/Dockerfile .
docker run --rm -p 8888:8888 -v "$PWD":/workspace defensive-ai-lab
```
Open the `http://127.0.0.1:8888/lab?token=...` link that Jupyter prints.

## Option 4 — no installation
Upload a lab script to Google Colab or Kaggle, run `!pip install -r requirements.txt` with the file from this folder, then run the script.

## TensorFlow (optional)
Only `labs/01-evasion-basics/fgsm_tensorflow.py` uses TensorFlow. Use a separate environment:
```bash
python -m venv .venv-tf && source .venv-tf/bin/activate
pip install -r environment/requirements-tensorflow.txt
```

## Why no CleverHans?
The original edition of the book recommended it. It is now effectively unmaintained and conflicts with current frameworks; ART and Foolbox provide the same attacks.
