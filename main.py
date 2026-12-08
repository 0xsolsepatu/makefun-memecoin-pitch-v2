#!/usr/bin/env python3
"""One-Line Memecoin Pitch — entry program.

Writes the pitch for DEDUCTIBLE, an invented memecoin, to /output/entry.txt.
The pitch is one sentence, 128 characters, inside the 1-160 gate.

Usage:
    python3 main.py [output-path]

The output path defaults to /output/entry.txt. No network, no secrets,
no randomness: the same bytes come out on every run.
"""

import os
import sys

PITCH = (
    "DEDUCTIBLE ($DEDUC) \u2014 the memecoin you can write off: "
    "every loss is a tax deduction in my heart, every gain is a rounding error."
)


def main(argv):
    target = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(PITCH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
