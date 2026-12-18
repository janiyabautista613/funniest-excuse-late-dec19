#!/usr/bin/env python3
"""Write one excuse for being late to entry.txt.

The line is built around a tiny, specific defeat: not traffic, not an
alarm, but a staring contest the speaker was too proud to walk away from.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late. A toddler in dinosaur pajamas beat me in a staring "
    "contest yesterday, and today was the rematch."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
