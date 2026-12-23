#!/usr/bin/env python3
"""Writes one word for the current Wi-Fi speed, plus a punchy note."""
import os
from pathlib import Path

ENTRY = "Fossilized. Archaeologists carbon-dated my loading screen yesterday."


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    note = ENTRY.split(". ", 1)[1]
    assert len(note.split()) <= 8, note
    assert len(note) <= 100, len(note)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
