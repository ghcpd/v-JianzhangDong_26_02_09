#!/usr/bin/env bash
set -e

# Ensure virtual environment exists
if [ ! -d ".venv" ]; then
  echo ".venv not found. Run setup.sh first."
  exit 1
fi

# Activate virtual environment
source .venv/bin/activate

# Run auto_test.py
python auto_test.py
