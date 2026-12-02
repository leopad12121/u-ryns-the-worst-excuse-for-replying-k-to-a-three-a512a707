#!/usr/bin/env python3
"""Write the competition entry: one funny one-line excuse.

Someone sends three careful paragraphs and gets a single letter back.
This program writes the excuse for that into entry.txt and nothing else.
It checks the sealed scorer's gate itself first (UTF-8, 1-280 chars,
one line, not blank) and refuses to write a line that fails it.
"""

from pathlib import Path
import os
import sys

EXCUSE = "I read it at 4am, fell asleep halfway through paragraph two, and woke up to find my cheek had typed k in my sleep."

MIN_CHARS = 1
MAX_CHARS = 280


def gate_ok(text):
    """True when text passes every published gate rule."""
    if not isinstance(text, str):
        return False
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        return False
    if text != text.strip() or not text.strip():
        return False
    if "\n" in text or "\r" in text:
        return False
    return True


def entry_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(out_dir) / "entry.txt"


def main():
    line = EXCUSE
    if not gate_ok(line):
        print(f"entry fails the gate: {len(line)} chars", file=sys.stderr)
        raise SystemExit(1)
    dest = entry_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)} chars to {dest}")


if __name__ == "__main__":
    main()
