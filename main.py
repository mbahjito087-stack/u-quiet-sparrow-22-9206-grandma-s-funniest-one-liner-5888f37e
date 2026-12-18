#!/usr/bin/env python3
"""Grandma's Funniest One-Liner — writes one grandma text (<=120 chars)."""

import os
import sys
from pathlib import Path

# Warm greeting, a little scare, the shrug of a punchline ("liked the
# quiet"), then straight back to business: dinner. Signed, of course,
# because grandma signs her texts.
LINE = (
    "Hi sweetie, I'm not dead, I put my phone on airplane mode "
    "in 2019 and liked the quiet. Dinner Sunday, 5pm. Grandma xx"
)


def main() -> None:
    # Gate: 1-120 characters, not only whitespace, single line.
    assert 1 <= len(LINE) <= 120 and LINE.strip() and "\n" not in LINE
    output = Path(
        sys.argv[1] if len(sys.argv) > 1
        else os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
