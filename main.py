#!/usr/bin/env python3
"""Phone battery at its last 3%: one brutally honest verdict line.

Deterministic entry for the make.fun bounty
"What Your Phone Battery Really Thinks of You Wins".
Writes the line to $OUTPUT_DIR/entry.txt (default /output/entry.txt)
and prints it to stdout.
"""

import os
from pathlib import Path

LINE = (
    "You charged me to 100% just to spend 97% stalking your ex's "
    "cousin's wedding photos; I need therapy, not electricity."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
