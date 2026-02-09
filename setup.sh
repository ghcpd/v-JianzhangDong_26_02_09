#!/bin/bash

# Setup script for Linux/macOS
# This script sets up the Python virtual environment and installs dependencies

echo "Setting up the project environment..."

# Check if Python 3.14 is available
if ! command -v python3.14 &> /dev/null; then
    echo "Python 3.14 is not installed. Please install Python 3.14 first."
    exit 1
fi

# Create virtual environment
echo "Creating virtual environment..."
python3.14 -m venv .venv

# Activate virtual environment
echo "Activating virtual environment..."
source .venv/bin/activate

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

echo "Setup complete. To activate the environment, run: source .venv/bin/activate"