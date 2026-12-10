"""Letter to Your Future Self: One Crypto Lesson.

Writes the entry letter to /output/entry.txt (or the path in
ENTRY_OUTPUT). Python 3 standard library only, no network,
deterministic: the same entry is written on every run.
"""

import os
import sys

ENTRY = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold at 2 a.m., half-asleep, because a red "
    "candle scared you — and woke to find the price had recovered before "
    "breakfast? You lost $340 and a week of sleep to a panic you chose "
    "in the dark.\n"
    "\n"
    "So now: never decide when you are tired or afraid. Sleep first. "
    "The chart will still be there in the morning, and so will you.\n"
    "\n"
    "Guard the calm. It was always the real wallet.\n"
    "\n"
    "— Me\n"
)


def main() -> int:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(os.path.abspath(output))
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
