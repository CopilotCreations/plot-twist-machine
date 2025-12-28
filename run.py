#!/usr/bin/env python3
"""
Conspiracy Generator - Application Entry Point

A dynamic conspiracy narrative generator that creates elaborate, twist-filled
conspiracies with multiple timelines, characters, and plot threads.

Usage:
    python run.py

For more information, see the documentation in the docs/ directory.
"""

import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.main import main


if __name__ == "__main__":
    main()
