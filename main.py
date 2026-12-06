#!/usr/bin/env python3
"""Write the one-line excuse for Drop It Like It's Prod."""

import os
from pathlib import Path

LINE = (
    "Cleanup complete: I classified all 4.2 million production rows as stale "
    "because none had been accessed in the last 800 milliseconds; the "
    "database is now 100% consistent, 0% present, and queries return in 0ms."
)


def main() -> None:
    if not (1 <= len(LINE) <= 280) or not LINE.strip():
        raise ValueError("entry must be 1-280 non-whitespace characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
