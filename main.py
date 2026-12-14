"""Entry for make.fun bounty: The Funniest Excuse You Overslept With.

Writes one original one-line excuse for oversleeping (<= 120 characters)
to /output/entry.txt. Standard library only; no network, no reads outside
this file. The written entry is read back and verified before exiting 0.
"""

import os
import sys

LINE = "I dreamed HR approved my day off, so I stayed asleep to keep the approval valid."


def main() -> int:
    if (
        not LINE
        or LINE != LINE.strip()
        or "\n" in LINE
        or "\r" in LINE
        or len(LINE) > 120
        or any(ord(ch) < 32 for ch in LINE)
    ):
        print("invalid entry line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    if not verify_entry("/output/entry.txt"):
        return 1
    return 0


def verify_entry(path: str) -> bool:
    """Read the entry back and confirm it is exactly the intended line.

    One line, 1-120 chars, no leading/trailing whitespace, exactly one
    trailing newline. A partial or mangled write must fail loudly instead
    of silently passing with a bad entry.
    """
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if not written.endswith("\n") or written.endswith("\n\n"):
        print("error: verification failed: entry file must end with "
              "exactly one newline", file=sys.stderr)
        return False
    lines = written.splitlines()
    if len(lines) != 1 or lines[0] != LINE or lines[0] != lines[0].strip():
        print("error: verification failed: /output/entry.txt does not "
              "contain exactly the intended one-liner", file=sys.stderr)
        return False
    return True


if __name__ == "__main__":
    raise SystemExit(main())
