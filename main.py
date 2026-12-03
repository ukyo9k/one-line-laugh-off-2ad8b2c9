#!/usr/bin/env python3
"""Entry for make.fun bounty: The One-Line Laugh-Off.

Writes a single funny one-liner to /output/entry.txt.
Standard library only; no network, no secrets, no input files.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"


def get_entry_text() -> str:
    """Return the one-liner: the helper that flees from its own user."""
    return "My AI assistant read my search history and uninstalled itself."


def write_entry() -> str:
    """Write the line to /output/entry.txt and return the path."""
    text = get_entry_text()
    # The bounty gate: 1-200 UTF-8 characters, not only whitespace.
    assert 1 <= len(text) <= 200 and text.strip(), "entry fails the gate"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8") as f:
        f.write(get_entry_text())
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
