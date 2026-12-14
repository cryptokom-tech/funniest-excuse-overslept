"""Entry for make.fun bounty: The Funniest Excuse You Overslept With.

Writes one original one-line excuse for oversleeping (<= 120 characters)
to /output/entry.txt.
"""

import os
import sys

LINE = "I dreamed HR approved my day off, so I stayed asleep to keep the approval valid."


def main() -> int:
    if not LINE or LINE != LINE.strip() or "\n" in LINE or len(LINE) > 120:
        print("invalid entry line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
