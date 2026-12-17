#!/usr/bin/env python3
"""Cat's Out-of-Office entry for @berkahmuse-2.

Angle: the bureaucratic cat who has taken over the owner's job —
self-promotion, cancelled meetings, a new office policy, and one
specific unexpected detail as the final punch.

Writes exactly one line (1-200 UTF-8 characters, not only whitespace)
to /output/entry.txt, or to $OUTPUT_DIR/entry.txt when OUTPUT_DIR is
set (used for local self-checks).
"""

import os
import sys

LINE = (
    "Out of office: my human's on vacation, so I, the cat, have "
    "promoted myself: meetings cancelled, vacuum banned, your "
    "performance review is 3 a.m. outside your bedroom door."
)


def validate(line: str) -> None:
    """Gate check, run before anything is written.

    The escalation -- meetings, vacuum, 3 a.m. review -- only lands if
    the memo reads clean, so stray padding or double spaces fail here
    rather than reaching the judge as a typo.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if line != line.strip() or "  " in line:
        raise ValueError("entry must have no padding or double spaces")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
