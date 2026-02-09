#!/bin/bash

# Test runner script for Linux/macOS
# This script activates the virtual environment and runs the automated tests

echo "Running automated tests..."

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Virtual environment not found. Please run setup.sh first."
    exit 1
fi

# Activate virtual environment
source .venv/bin/activate

# Run the automated test script
python auto_test.py

echo "Test run complete. Check logs/test_run.log for results."