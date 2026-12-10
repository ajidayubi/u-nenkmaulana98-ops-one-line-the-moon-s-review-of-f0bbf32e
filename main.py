#!/usr/bin/env python3
"""Write the Moon's one-line review of Earth to /output/entry.txt.

Gate (from the competition rules): UTF-8 text, 1 to 140 characters,
not only whitespace, one line, English, no links or lists.
"""
import os
import sys

LINE = (
    "Four billion years I pulled your tides; then your lights blinked on, "
    "you stared back, left footprints in my dust \u2014 and never called. "
    "\u2605\u2605\u2605\u2605\u2606"
)


def validate(line):
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError("line is %d chars, gate allows 1-140" % len(line))
    if "http" in line or "www." in line:
        raise ValueError("links are not allowed")
    return line


def output_path():
    # The grader mounts /output; locally fall back to the working directory.
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    return os.path.join(os.getcwd(), "entry.txt")


def main():
    line = validate(LINE)
    path = output_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    with open(path, encoding="utf-8") as fh:
        written = fh.read().rstrip("\n")
    if written != line:
        print("read-back mismatch", file=sys.stderr)
        return 1
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
