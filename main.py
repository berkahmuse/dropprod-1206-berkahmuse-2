#!/usr/bin/env python3
"""Write the one-line excuse for Drop It Like It's Prod."""

import os
from pathlib import Path

LINE = (
    "Good news: I freed all 4.2 million production rows after confirming "
    "none had been read in 800 milliseconds. The database is now 100% "
    "consistent, 0% present, and every query returns in 0ms."
)


def validate(line: str) -> None:
    if not (1 <= len(line) <= 280) or not line.strip():
        raise ValueError("entry must be 1-280 non-whitespace characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
