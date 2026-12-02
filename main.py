"""Pitch a Game in One Line — make.fun bounty entry.

Entry (v4, 124 characters, limit 140):
Deadletter Office: you deliver undelivered letters for ghosts, and every reply rewrites the sender's fate — including yours.

The entry is a single line naming an original game and its hook.
"""

import os
from pathlib import Path

ENTRY = "Deadletter Office: you deliver undelivered letters for ghosts, and every reply rewrites the sender's fate — including yours."


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
