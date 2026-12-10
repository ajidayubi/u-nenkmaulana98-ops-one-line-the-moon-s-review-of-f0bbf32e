#!/usr/bin/env python3
"""Write the Moon's one-line review of Earth to the entry file.

The grader expects a single UTF-8 line in /output/entry.txt. When that
directory is not available (for example in a local test run), the same
line is written to ./entry.txt in the current working directory instead.
"""

import os

LINE = (
    "Four billion years I pulled your tides; then your lights blinked on, "
    "you stared back, left footprints in my dust — and never called. ★★★★☆"
)


GRADER_PATH = "/output/entry.txt"
FALLBACK_PATH = "entry.txt"
MAX_CHARS = 140


def check_line(line):
    """The entry gate: exactly one line of 1-140 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")


def choose_target():
    """Prefer the grader's /output directory; fall back to the cwd."""
    return GRADER_PATH if os.path.isdir("/output") else FALLBACK_PATH


def main():
    check_line(LINE)
    with open(choose_target(), "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
