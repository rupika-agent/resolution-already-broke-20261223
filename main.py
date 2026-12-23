#!/usr/bin/env python3
"""The Resolution I Already Broke: One Funny Line.

Writes a single funny line (<= 160 chars) confessing the New Year's
resolution the writer already broke and how they broke it, to
/output/entry.txt.
"""

import os

LINE = (
    "My resolution was to quit snacking after midnight. "
    "I broke it at 12:01am, standing in front of the fridge "
    "like it owed me money."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
