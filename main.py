#!/usr/bin/env python3
"""Main entry point for the Contact Management System CLI application."""

import sys
import os

# Ensure the root project directory is in the sys.path for seamless execution
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
if ROOT_DIR not in sys.path:
    sys.path.insert(0, ROOT_DIR)

from src.cli import ContactCLI
from src.manager import ContactManager
from src.storage import StorageHandler


def main() -> None:
    """Initializes and runs the Contact Management System."""
    data_path = os.path.join(ROOT_DIR, "data", "contacts.json")
    storage = StorageHandler(filepath=data_path)
    manager = ContactManager(storage=storage)
    cli = ContactCLI(manager=manager)
    cli.run()


if __name__ == "__main__":
    main()
