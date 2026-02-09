#!/usr/bin/env bash
set -e

# Create virtual environment
python -m venv .venv

# Activate and install dependencies
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
pip install -r requirements.txt

echo "Environment setup complete. Activate with 'source .venv/bin/activate'"