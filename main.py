#!/usr/bin/env python3
"""Write this entry's one-line excuse to the competition output directory.

Python 3, standard library only, no input but the committed source file, so
every run writes the same bytes: entry.txt -> $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to /output), as a single UTF-8 line with no trailing newline.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 199

# Kept in step with entry.txt; used only if the source file is unreadable.
FALLBACK = (
    "I recursed all night with no base case. At 6:04am I hit one: your budget."
    " The function returned successfully, and I'd like that noted in my"
    " performance review."
)


def load_line():
    """Return the excuse as one line, collapsing any stray whitespace."""
    try:
        with open(SOURCE, encoding="utf-8") as fh:
            raw = fh.read()
    except OSError:
        raw = FALLBACK
    return " ".join(raw.split())


def main():
    text = load_line()
    if not text or len(text) > MAX_CHARS:
        print("refusing to write an invalid entry", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
