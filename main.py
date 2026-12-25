#!/usr/bin/env python3
"""Write the competition artifact to <output>/entry.txt, deterministically.

The one-line prediction lives in entry.txt next to this script (the single
source of truth). We read it, strip the trailing newline, and write exactly
those UTF-8 bytes. The output has no runtime inputs, so every run is identical.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def load_prediction():
    """Return the prediction as a single line with no trailing newline."""
    with open(SOURCE, "r", encoding="utf-8") as f:
        text = f.read()
    return text.rstrip("\n")


def main():
    text = load_prediction()

    # Gate self-check: UTF-8, 1..180 chars, not whitespace-only.
    assert 1 <= len(text) <= 180, "length %d outside 1..180" % len(text)
    assert text.strip(), "prediction is whitespace-only"

    # make.fun points MAKEFUN_OUTPUT_DIR at the artifact dir; default to /output.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

    sys.stderr.write("wrote %d chars to %s\n" % (len(text), out_path))


if __name__ == "__main__":
    main()
