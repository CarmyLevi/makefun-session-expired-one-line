#!/usr/bin/env python3
"""Write the one-line expired-session notice to entry.txt.

The notice opens with the familiar expired-session wording, reassures
the reader that the password still works, then lands the punchline on
its final words: it is the last four hours of the reader's life that
timed out. Setup never telegraphs the turn; the sting is recognition.
"""

import os
from pathlib import Path

# The joke is a reassurance that turns on its final words: the password
# still works — it is the last four hours of the reader's life that timed out.
LINE = (
    "Your session expired — please log in again. Your password still "
    "works; it's the last four hours of your life that timed out."
)


def validate(line: str) -> str:
    """Enforce the gate: one line, 1-199 UTF-8 characters, no padding,
    so the entry the judge reads is exactly the line written here."""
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
