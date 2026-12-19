# Defensive AI companion labs
# CPU:  docker build -t defensive-ai-lab -f environment/Dockerfile .
#       docker run --rm -p 8888:8888 -v "$PWD":/workspace defensive-ai-lab
# GPU:  add --gpus all to docker run (needs the NVIDIA Container Toolkit) and
#       change the FROM line to a pytorch/pytorch:*-cuda*-runtime image.
FROM python:3.11-slim

ENV PIP_NO_CACHE_DIR=1 PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /workspace

RUN apt-get update && apt-get install -y --no-install-recommends git \
    && rm -rf /var/lib/apt/lists/*

COPY environment/requirements.txt /tmp/requirements.txt
# CPU-only PyTorch wheels keep the image small
RUN pip install --index-url https://download.pytorch.org/whl/cpu torch torchvision \
    && pip install -r /tmp/requirements.txt

# Run as a non-root user (the original used --allow-root)
RUN useradd -m lab && chown -R lab /workspace
USER lab

EXPOSE 8888
# Jupyter prints a login URL with a token; do not disable the token.
CMD ["jupyter", "lab", "--ip=0.0.0.0", "--port=8888", "--no-browser"]
