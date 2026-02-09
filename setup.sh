#!/bin/bash

# Setup script for Linux/macOS environments
# This script sets up a Python virtual environment and installs dependencies

set -e  # Exit on error

echo "======================================"
echo "Environment Setup Script"
echo "======================================"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 is not installed or not in PATH"
    exit 1
fi

# Print Python and pip versions
echo "Python version: $(python3 --version)"
echo "Pip version: $(python3 -m pip --version)"

# Remove existing virtual environment if it exists
if [ -d ".venv" ]; then
    echo "Removing existing virtual environment..."
    rm -rf .venv
fi

# Create virtual environment
echo "Creating virtual environment under .venv/..."
python3 -m venv .venv

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
python -m pip install --upgrade pip

# Install dependencies
echo "Installing dependencies from requirements.txt..."
pip install -r requirements.txt

# Create logs directory if it doesn't exist
mkdir -p logs

# Create .gitignore if it doesn't exist
if [ ! -f ".gitignore" ]; then
    echo "Creating .gitignore..."
    echo ".venv/" > .gitignore
    echo "__pycache__/" >> .gitignore
    echo "*.pyc" >> .gitignore
    echo ".pytest_cache/" >> .gitignore
    echo ".coverage" >> .gitignore
    echo "logs/" >> .gitignore
else
    # Add .venv/ to .gitignore if not already present
    if ! grep -q "^\.venv/\$" .gitignore; then
        echo ".venv/" >> .gitignore
    fi
fi

echo "======================================"
echo "Environment setup complete!"
echo "To activate the virtual environment, run:"
echo "  source .venv/bin/activate"
echo "======================================"
