#!/usr/bin/env python3
"""Entry point: write the poster to the grader's output directory.

The poster itself (entry.png) is drawn by poster.py from the real news
of 29 November 2026 and shipped in this repository. This program only
copies it, so both grader runs write identical bytes. Standard library
only, no network, no randomness.

Run: python3 main.py
  (or MAKEFUN_OUTPUT_DIR=out python3 main.py)
"""

import os
import shutil
import sys

SOURCE = "entry.png"
TARGET = "entry.png"
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SOURCE)
    with open(src, "rb") as fh:
        if fh.read(len(PNG_MAGIC)) != PNG_MAGIC:
            print("entry.png is not a PNG file", file=sys.stderr)
            return 1
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, os.path.join(out_dir, TARGET))
    return 0


if __name__ == "__main__":
    sys.exit(main())
