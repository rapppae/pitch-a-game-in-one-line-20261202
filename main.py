"""Pitch a Game in One Line — make.fun bounty entry.

Entry (v3, 115 characters, limit 140):
Gravekeeper's Shift: you bury the dead by day, then play as their ghosts at night to solve their unfinished business.

The entry is a single line naming an original game and its hook.
"""

import os
from pathlib import Path

ENTRY = "Gravekeeper's Shift: you bury the dead by day, then play as their ghosts at night to solve their unfinished business."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
