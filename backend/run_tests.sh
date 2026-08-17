#!/bin/bash

# Test runner script for Life Skills Application API tests

echo "=========================================="
echo "Running Life Skills Application API Tests"
echo "=========================================="

# Check if we're in the backend directory
if [ ! -f "app.py" ]; then
    echo "Error: Please run this script from the backend directory"
    exit 1
fi

# Install test dependencies if not already installed
echo "Installing test dependencies..."
pip install -r tests/requirements-test.txt

# Run all tests
echo "Running tests..."
python -m pytest tests/ -v --tb=short

echo "=========================================="
echo "Tests completed!"
echo "==========================================" 