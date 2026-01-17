#!/usr/bin/env python3
"""
Main entry point for the Todo Application.

This module runs the console-based todo application with in-memory storage.
It provides a menu-driven interface for managing tasks.
"""

import sys
import os

# Add the project root directory to the Python path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from todo_app.cli.menu import run_cli_loop


def main():
    """
    Main function to start the todo application.
    """
    run_cli_loop()


if __name__ == "__main__":
    main()