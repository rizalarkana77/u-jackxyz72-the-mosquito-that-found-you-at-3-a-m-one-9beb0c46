"""The mosquito files its review.

Finisher revision: the line is assembled from the three
coordinates the brief demands -- the time (3:07 a.m.), where on
the body it bit (behind the left ear), and the place in the room
it hid (the pillow seam) -- each checked before assembly, then
the punchline frames the bite as a one-star review the sleeper
will be reading, and scratching at, all morning. All of it must
fit in at most 100 characters.
"""

import os
import sys

LIMIT = 100

TIME = "3:07 a.m."
BODY_PART = "behind your left ear"
ROOM_PLACE = "the pillow seam"
PUNCHLINE = "I left a review you can't scratch off."


def build_line() -> str:
    """Assemble time, body part, room place, and punchline."""
    return f"{TIME}, {BODY_PART} via {ROOM_PLACE} \u2014 {PUNCHLINE}"


def validate(text: str) -> str:
    """Enforce the gate: one line, <=100 chars, all coordinates named."""
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    if "http" in text or "@" in text:
        raise ValueError("no links or handles")
    for required in (TIME, BODY_PART, ROOM_PLACE):
        if required not in text:
            raise ValueError(f"missing required detail: {required}")
    return text


def main() -> int:
    line = validate(build_line())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)}/{LIMIT} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
