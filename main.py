#!/usr/bin/env python3
"""Write a dying laptop's funniest last line to /output/entry.txt.

The laptop is at 1% battery with a flickering screen. Its last words
should sound panicked and resigned at once: it is not merely switching
off, it is quitting -- and taking the unsaved thesis down as art.
"""

import os
from pathlib import Path

LINE = (
    "I'm at 1% and flickering my resignation: "
    "your unsaved thesis is now performance art."
)


def validate(line: str) -> None:
    """Enforce the competition gate plus the joke's own markers."""
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line must be 1-120 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip() or not line.strip():
        raise ValueError("line must not be blank or padded with whitespace")
    if not line.isascii():
        raise ValueError("line must be plain English ASCII text")
    for marker in ("1%", "flickering", "resignation"):
        if marker not in line:
            raise ValueError(f"line must keep its dying-laptop marker: {marker}")


def main() -> None:
    validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").rstrip("\n")
    if written != LINE:
        raise RuntimeError("read-back does not match the intended line")
    validate(written)
    print(f"{LINE} ({len(LINE)} characters)")


if __name__ == "__main__":
    main()
