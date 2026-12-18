#!/usr/bin/env python3
"""Write the one-line status update entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Day three update: the five-minute task has been promoted to "
    "legacy infrastructure, with its own parking spot in my context window."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
