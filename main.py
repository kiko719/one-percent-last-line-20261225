#!/usr/bin/env python3
"""One Percent, One Last Line: a dying phone's final request.

The speaker is unmistakably the phone itself: it refuses rescue and
spends its last percent on mercy instead — silence the family group
chat. The 1% urgency is carried all the way into the punchline, so
the sticker joke lands as the phone's final judgment on its own end.
"""

import os
import sys

# The line is assembled from its beats so the timing stays explicit:
# the refusal, the dying wish, then the sticker punchline.
BEATS = (
    "At 1%, don't save me",
    "mute the family group. My last 1% deserves better than 47 'ok' stickers.",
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
    if not line.startswith("At 1%, "):
        raise ValueError("entry must open on the 1% urgency")
    if line.count("1%") != 2:
        raise ValueError("the 1% must return in the punchline, exactly twice")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line.endswith("'ok' stickers."):
        raise ValueError("entry must close on the sticker punchline")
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
