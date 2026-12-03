#!/usr/bin/env python3
"""Adulthood, Reviewed in One Sentence — make.fun entry.

One single-line product review of being an adult, written to
/output/entry.txt.

The gate wants UTF-8 text of 1 to 160 characters, not only
whitespace, at most 25 words, a single line. The line is fixed, so
every run writes byte-identical output: no randomness, no clock, no
network, pure Python 3.13 standard library.

How it works: ENTRY_LINE holds the review. validate() checks it
against the gate — one single line, 1 to 160 characters, at most 25
words, not blank. destination() picks the output directory from
MAKEFUN_OUTPUT_DIR (default "/output"). write_line() writes the
line and reads it back to prove the file on disk is exactly the
line that was validated.
"""

from pathlib import Path

import os
import sys

ENTRY_LINE = (
    "Adulthood promised freedom and delivered a calendar full of "
    "appointments I made myself, plus bills for the privilege — "
    "one star, would not recommend."
)

MAX_CHARS = 160
MAX_WORDS = 25


def validate(line):
    """Check the line against the gate: 1-160 chars, <=25 words."""
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no line breaks")
    if len(line) > MAX_CHARS:
        raise ValueError("line is %d chars, over the %d limit"
                         % (len(line), MAX_CHARS))
    if len(line.split()) > MAX_WORDS:
        raise ValueError("line is %d words, over the %d limit"
                         % (len(line.split()), MAX_WORDS))
    line.encode("utf-8")
    return line


def destination():
    """Return the output directory: MAKEFUN_OUTPUT_DIR, or "/output"."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def write_line(line, out_dir):
    """Write line to entry.txt in out_dir, then read it back."""
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(line, encoding="utf-8", newline="\n")
    if path.read_text(encoding="utf-8") != line:
        raise ValueError("read-back mismatch: entry.txt differs from the line")
    return path


def main():
    line = validate(ENTRY_LINE)
    path = write_line(line, destination())
    print("wrote %d chars to %s" % (len(line), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
