#!/usr/bin/env python3
"""Excuse line for the vanished production database, berkahmuse-2 edition."""

import os
from pathlib import Path

OPENING = "Good news: I archived all 4.2 million production rows into the void"
REASON = "after none of them had been read for a full 800 milliseconds."
PAYOFF = "It is now 100% consistent, 0% present, and every query returns in 0ms."
EXCUSE = f"{OPENING} {REASON} {PAYOFF}"
MAX_CHARS = 280


def check_excuse(text: str) -> str:
    cleaned = text.strip()
    assert cleaned, "the excuse must not be blank"
    assert len(cleaned) <= MAX_CHARS, "the excuse exceeds the gate limit"
    assert "\n" not in cleaned, "the excuse must stay on one line"
    assert "\r" not in cleaned, "carriage returns are not welcome here"
    return cleaned


def write_entry() -> Path:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    entry_path = target_dir / "entry.txt"
    entry_path.write_text(check_excuse(EXCUSE), encoding="utf-8")
    return entry_path


if __name__ == "__main__":
    write_entry()
