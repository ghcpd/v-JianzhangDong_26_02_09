#!/bin/bash

# Activate virtual environment
source .venv/bin/activate

# Ensure logs dir
mkdir -p logs

# Run tests
python auto_test.py
