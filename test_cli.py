#!/usr/bin/env python3
"""
Test CLI Mode - Demonstrates command-line argument functionality
"""

import sys
import os

# Simulate command-line arguments
sys.argv = ['rename_files.py', '--input-folder', 'sample_files', '--dry-run']

# Import and run
from rename_files import main

if __name__ == "__main__":
    main()
