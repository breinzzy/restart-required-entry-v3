#!/usr/bin/env python3
"""
Restart Required to Update: The Honest One-Line Popup — v2 entry.

Why this line is strong (v1 ranked #1722/3590 in round 1, so this is a
full framing change, not a tweak):

- Trivial reason: the restart is not for security or progress, it is to
  move one button three pixels. The disproportion between cause and
  consequence is the joke, and it lands in the first sentence.
- Dead escape hatch: 'Remind me later' is grayed out. Everyone has
  stared at that disabled button; naming it makes the helplessness
  concrete instead of generic.
- The tab that matters: among the 40 tabs, the one singled out is not
  work or research, it is an apology finally worded right. That is the
  painful, specific, human loss — a sentence you cannot retype the
  same way twice.
- Irreversible ending: "will not be restored" closes every loophole.
  No session restore, no undo, no hope. The popup is honest to the end.

The program writes exactly this one line (186 characters) plus a
trailing newline to /output/entry.txt, validates it (1-199 characters,
single line, trimmed), then reads it back and checks it matches.
"""

import os
import sys

LINE = (
    "Restart required in 10 seconds to move one button three pixels. "
    "'Remind me later' is grayed out, and your 40 tabs \u2014 including "
    "the apology you finally worded right \u2014 will not be restored."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line length {len(line)} outside 1-199")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must be trimmed")
    if "Restart required" not in line:
        raise ValueError("line must contain 'Restart required'")
    if "40 tabs" not in line:
        raise ValueError("line must contain '40 tabs'")


def main() -> int:
    validate(LINE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()

    if written != LINE + "\n":
        print("read-back check failed", file=sys.stderr)
        return 1

    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
