#!/bin/bash

# Test script for Linux/macOS
# This script runs all test files in the tests/ directory

set -e  # Exit on error

echo "======================================"
echo "Running Test Suite"
echo "======================================"

# Create logs directory if it doesn't exist
mkdir -p logs

# Check if virtual environment exists
if [ ! -d ".venv" ]; then
    echo "Error: Virtual environment not found. Please run setup.sh first."
    exit 1
fi

# Activate virtual environment
source .venv/bin/activate

# Print environment info
echo "Python executable: $(which python)"
echo "Python version: $(python --version)"
echo "Pip version: $(python -m pip --version)"
echo ""

# Run test scripts
echo "Executing test scripts..."
for test_file in tests/*.py; do
    if [ -f "$test_file" ]; then
        echo "Running $test_file..."
        python "$test_file"
    fi
done

echo "======================================"
echo "Test execution complete!"
echo "======================================"
