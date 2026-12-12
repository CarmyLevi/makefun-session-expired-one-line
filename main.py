#!/usr/bin/env python3
"""Write the one-line expired-session notice to entry.txt.

Three beats, each one sentence. First the exact familiar notice —
session expired, log in again — so recognition is instant. Then the
corporate reassurance turns: "for your security" confesses that the
system deleted the unsaved work only its owner could see, protecting
private work by destroying it. The final sentence is three deadpan
words: the deadline, the one thing the reader wanted to expire,
survived. No beat explains the joke; the last words carry it.

The validator below guards that craft mechanically: it pins the
opening notice, forbids double spaces and control characters, and
requires the em-dash to sit between single spaces, so the line the
judge reads is character-for-character the line composed here.
"""

import os
from pathlib import Path

# Beat one is the real notice, beat two is the security irony in the
# system's own voice ("we deleted"), beat three is the punchline
# isolated as its own sentence so nothing dilutes the final words:
# "Your deadline survived."
LINE = (
    "Your session expired — please log in again. For your security, we "
    "deleted the unsaved work only you could see. Your deadline survived."
)


def validate(line: str) -> str:
    """Enforce the gate: one line, 1-199 UTF-8 characters, no padding,
    no double spaces, no control characters, the em-dash spaced with
    single spaces, opening on the exact familiar notice, so the
    entry the judge reads is exactly the line written here."""
    if not 1 <= len(line) <= 199:
        raise ValueError(f"line must be 1-199 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("line must not contain double spaces")
    if not line.startswith("Your session expired"):
        raise ValueError('line must start with "Your session expired"')
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("line must not contain control characters")
    if "—" in line and " — " not in line:
        raise ValueError("em-dash must be surrounded by single spaces")
    line.encode("utf-8")  # raises if not encodable
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
