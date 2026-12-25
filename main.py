#!/usr/bin/env python3
"""One Percent, One Last Line: a dying phone's final request.

The phone spends its last percent not on a charger plea but on mercy:
silence the family group chat, whose endless 'ok' stickers are the
real slow death. The punch lands on the very last words.
"""

import os
import sys

# The line is assembled from its beats so the timing stays explicit:
# dramatic setup, the dying wish, then the sticker punchline.
BEATS = (
    "If I die at 1%, mute the family group in my honor",
    "47 'ok' stickers is no way to go.",
)
EM_DASH = "\u2014"


def compose() -> str:
    """Join the beats with an em dash: no space, so the punch snaps in."""
    return EM_DASH.join(BEATS)


def check(line: str) -> None:
    """Refuse to ship anything outside the gate: UTF-8, 1-159 chars."""
    if not line.strip():
        raise ValueError("entry line is blank")
    if line != line.strip() or "\n" in line or "\r" in line:
        raise ValueError("entry must be one line with no padding or newline")
    if line.count(EM_DASH) != 1:
        raise ValueError("entry must carry exactly one em-dash turn")
    if not 1 <= len(line) <= 159:
        raise ValueError(f"entry line is {len(line)} chars, gate is 1-159")
    line.encode("utf-8")  # raises if the text cannot be UTF-8


def write_entry(line: str) -> str:
    """Write the line to /output/entry.txt, falling back locally in dev."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line)
        return path
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(line)
        return path


def main() -> int:
    line = compose()
    check(line)
    path = write_entry(line)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
