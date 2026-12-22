"""The mosquito files its review.

The brief demands all three coordinates in at most 100 characters:
the time (3:07 a.m.), the place in the room (the pillow seam, its
hiding spot), and where on the body it bit (behind the left ear).
The joke is the framing: the bite is a one-star review the sleeper
will be reading, and scratching at, all morning.
"""

import os
import sys

LIMIT = 100

LINE = (
    "3:07 a.m., behind your left ear from the pillow seam "
    "\u2014 I left a review you can't scratch off."
)


def validate(text):
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    for required in ("3:07 a.m.", "pillow seam", "left ear"):
        if required not in text:
            raise ValueError(f"missing required detail: {required}")
    return text


def main():
    line = validate(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
