#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes one bold, falsifiable prediction about Bitcoin and AI in 2027
to /output/entry.txt: a single line of 1-180 UTF-8 characters.

The prediction commits to two checkable claims a reader in 2027 can
call right or wrong: a Bitcoin price threshold with a date, and the
first AI agent closing a seven-figure deal on-chain with no human
in the loop.
"""

import os
import sys

PREDICTION = (
    "Bitcoin tops $250,000 by 31 December 2027, while the first AI agent "
    "closes a $1M deal on-chain with no human in the loop."
)


def output_dir():
    """Resolve the output directory from the environment, never from cwd."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

def main():
    text = PREDICTION.strip()
    if not 1 <= len(text) <= 180:
        print(
            "prediction is %d characters, must be 1-180" % len(text),
            file=sys.stderr,
        )
        return 1
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    print("wrote %d characters to %s" % (len(text), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
