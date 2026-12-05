#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Emits the entry's single prediction line to /output/entry.txt.
Standard library only; no network, no clock, same bytes every run.
"""

import os
from pathlib import Path

MAX_CHARS = 180

LINE = "Bitcoin closes 2027 above $250,000, and the year's biggest single BTC buy is placed by an autonomous AI agent, not a human desk."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUTPUT_FILE = OUTPUT_DIR / "entry.txt"


def validate(line: str) -> str:
    """Enforce the competition gate before anything is written.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to
    MAX_CHARS characters, not only whitespace, and the task requires
    exactly one line. Fail loudly instead of writing a bad entry.
    """
    if not line or not line.strip():
        raise ValueError("line must not be empty or whitespace-only")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if any(ord(c) < 32 for c in line):
        raise ValueError("line must not contain control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} chars, gate allows at most {MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    line.encode("utf-8")  # must be valid UTF-8
    return line


def main() -> None:
    os.umask(0o022)
    line = validate(LINE)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text(line, encoding="utf-8")
    os.chmod(OUTPUT_FILE, 0o644)
    # Read it back and re-check the gate on the file as written.
    written = OUTPUT_FILE.read_text(encoding="utf-8")
    if written != line:
        raise ValueError("written file does not match the validated line")
    if not (1 <= len(written) <= MAX_CHARS):
        raise ValueError(
            f"written file is {len(written)} chars, gate allows 1-{MAX_CHARS}"
        )
    print(f"Wrote {OUTPUT_FILE}: {line!r} ({len(line)} chars, gate 1-{MAX_CHARS})")


if __name__ == "__main__":
    main()
