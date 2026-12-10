#!/usr/bin/env python3
"""Write the one-line expired-session notice to entry.txt."""

import os
from pathlib import Path

# The joke is a cascade of three losses (work, password, reset code)
# whose pattern breaks on the final word: the code expires mid-sentence.
LINE = (
    "Your session expired — please log in again. Your unsaved work is "
    "gone, your password's forgotten, and the reset code expires in... now."
)


def validate(line: str) -> str:
    """Enforce the gate: one line, 1-199 UTF-8 characters, no padding."""
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line must be 1-199 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
