#!/usr/bin/env python3
"""Emit the one-line 'Works On My Machine' entry."""

import os
from pathlib import Path

LINE = "It only runs when the lid rests at forty-two degrees and I promise it dinner."


def _validate_line(line: str) -> str:
    """Ensure the entry is a clean, single-line string within 1..160 chars and without URLs."""
    if not line or line != line.strip():
        raise ValueError("Entry must be non-empty without leading or trailing whitespace.")
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must be a single line.")
    if len(line) > 160:
        raise ValueError("Entry must be at most 160 characters.")
    lowered = line.lower()
    if "http://" in lowered or "https://" in lowered:
        raise ValueError("Entry must not contain URLs.")
    return line


def main() -> int:
    entry = _validate_line(LINE)
    print(entry)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    if output_dir.is_dir():
        try:
            (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
        except OSError:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
