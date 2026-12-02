#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth - make.fun entry.

Writes the one-line one-star review to /output/entry.txt (UTF-8).

The entry: One star: great views, terrible landlords. The weather
changes its mind hourly, and the rent is paid in disasters.
"""

import sys
from pathlib import Path

ENTRY = "One star: great views, terrible landlords. The weather changes its mind hourly, and the rent is paid in disasters."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 159


def validate_entry(text):
    """Competition gate: the entry must be 1-159 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1-159 chars, got %d" % len(text))
    # No leading/trailing whitespace: a stray space would silently change the entry.
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # A review is one complete sentence with a verdict in it.
    if not text.endswith("."):
        raise ValueError("review must end with a full stop")
    if len(text.split()) < 5:
        raise ValueError("review must be at least 5 words")
    # The review only works if it gives the one-star verdict.
    if "One star" not in text:
        raise ValueError("review must start with the one-star verdict")
    return text


def write_entry(text, path=OUTPUT_PATH):
    """Write the validated entry to path, creating folders as needed."""
    checked = validate_entry(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(checked, encoding="utf-8")
    # Round-trip check: what landed on disk must be exactly the entry.
    if path.read_text(encoding="utf-8") != checked:
        raise IOError("entry on disk does not match validated text")
    return path


def main():
    path = write_entry(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
