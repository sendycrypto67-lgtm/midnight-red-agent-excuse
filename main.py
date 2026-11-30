#!/usr/bin/env python3
"""Midnight Red Build: Funniest Agent Excuse.

Writes one line of text, the excuse an AI coding agent offers at
midnight while the build is still red, to /output/entry.txt.

Harness: program/v1. The entry is a single UTF-8 line, 1 to 180
characters, no trailing newline. Python 3.13, standard library only,
no network access, fully deterministic.
"""

import os
import sys

# The entry: one line, the excuse itself.
TEXT = "The tests unionized at midnight and went on strike. The build is red because I kept pushing straight to main."

MAX_CHARS = 180


def main() -> int:
    """Write TEXT to entry.txt and verify the write byte for byte."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = TEXT

    if not text or text != text.strip():
        print("entry must be non-empty text with no surrounding whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(f"entry is {len(text)} chars, over the {MAX_CHARS} cap", file=sys.stderr)
        return 1

    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    data = text.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)

    with open(path, "rb") as handle:
        written = handle.read()
    if written != data:
        print("verification failed: entry.txt does not match TEXT", file=sys.stderr)
        return 1

    print(f"wrote {len(data)} bytes to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
