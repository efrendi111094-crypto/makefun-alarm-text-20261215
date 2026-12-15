#!/usr/bin/env python3
"""A 5 a.m. alarm clock texts you like a coworker who made promises for you.

The joke is not the snooze button (everyone's done that). It's social
pressure from an unlikely source: the alarm has already told the rooster
you're covering his shift, so staying in bed isn't laziness anymore --
it's leaving a colleague hanging and risking a formal grievance from a
bird. One line, ends with a period, well inside the 140-character gate.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Morning. I told the rooster you'd cover his 5 a.m. shift today, "
    "so get up before he files a grievance."
)
MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> None:
    """Enforce the bounty gate: one line, 1-140 chars, ends with a period."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; gate is {MIN_CHARS}-{MAX_CHARS}")
    if not line.endswith("."):
        raise ValueError("entry must end with a period")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    if not line[0].isupper():
        raise ValueError("a text this confident should start capitalised")


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = Path(raw)
    path.mkdir(parents=True, exist_ok=True)
    return path


def main() -> int:
    validate(LINE)
    target = output_dir() / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")

    # Read-back verify: what landed on disk must match exactly.
    written = target.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise RuntimeError(f"read-back mismatch: {written!r} != {LINE!r}")
    validate(written.rstrip("\n"))

    print(f"wrote {target} ({len(LINE)}/{MAX_CHARS} chars): {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
