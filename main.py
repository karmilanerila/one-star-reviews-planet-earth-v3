#!/usr/bin/env python3
"""One-star review of Planet Earth, V3.

The program writes one plain-text review to ``entry.txt`` under the
grader output directory. The angle: gravity as a petty thief. Every
laundry load loses exactly one sock, and gravity has never returned a
single one -- a concrete object (the missing sock), one specific
surprising mechanism (gravity hoarding it), framed as a review of the
planet itself, not of weather or Mondays. It is a flaw every reader
has met in their own home, and the punchline still lands on a second
read.

Stdlib only, no network. The file is written directly with
``Path.write_bytes`` and chmod 0644 (no temp files, so the collector
running as another user can read it).
"""

from pathlib import Path

REVIEW = (
    "One star. Gravity steals one sock from every load "
    "and has never returned a single one."
)

LOWER = 1
UPPER = 159


def sealed_gate(text):
    """The sealed scorer's validity rules, enforced before writing."""
    if not isinstance(text, str):
        raise TypeError("review must be text")
    if not text.strip():
        raise ValueError("review must not be blank")
    if not LOWER <= len(text) <= UPPER:
        raise ValueError(
            "review must be %d-%d chars, got %d" % (LOWER, UPPER, len(text))
        )
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("review must be plain printable text")
    text.encode("utf-8")
    return text


def entry_path():
    """Output file, honouring MAKEFUN_OUTPUT_DIR."""
    import os

    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output") / "entry.txt"


def write_entry():
    """Validate, write, and confirm the review on disk."""
    line = sealed_gate(REVIEW)
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(line.encode("utf-8"))
    path.chmod(0o644)
    # Read back what landed on disk and re-check it: the file the
    # collector reads must be exactly the validated line, byte for byte.
    landed = path.read_bytes().decode("utf-8")
    if landed != line:
        raise ValueError("written entry does not match the validated review")
    sealed_gate(landed)
    print("wrote %s (%d chars)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(write_entry())
