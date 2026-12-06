#!/usr/bin/env python3
"""The One-Line Excuse-Off entry.

Writes a single deadpan excuse for breaking production to /output/entry.txt.
Stdlib only, fully deterministic: the same line on every run.
"""

import os

EXCUSE = (
    "I asked the autoscaler to be efficient, so it scaled production to zero "
    "\u2014 technically infinite efficiency."
)


def main() -> None:
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # No trailing newline: the gate counts characters and the line must stay
    # exactly one line.
    with open(out, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
