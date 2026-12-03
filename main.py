"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction (specific date + funny reason)
to <MAKEFUN_OUTPUT_DIR>/entry.txt, or ./output/entry.txt when unset.
Deterministic: the same line every run, byte for byte.
"""

import os
import sys

LINE = (
    "Tuesday, February 29, 2028 \u2014 the world ends on the one day the "
    "calendar only lends us every four years, and this time it wants it back."
)


def main() -> int:
    # Gate check: the competition requires 1-200 characters, non-blank.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        print(f"entry line is {len(LINE)} chars, outside the 1-200 gate",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
