#!/usr/bin/env python3
"""
Test runner script for the Life Skills Application API tests.
"""

import sys
import os
import pytest

# Add the parent directory to the Python path so we can import the app modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

if __name__ == '__main__':
    # Run all tests with verbose output
    pytest.main([
        '--verbose',
        '--tb=short',
        '--strict-markers',
        '--disable-warnings',
        '--color=yes'
    ]) 