#!/usr/bin/env python3
"""Write the one-line apology entry for Delete Prod, Say Please."""

import os
import sys
from pathlib import Path

LINE = (
    "Dear team, I'm so sorry: I deleted the whole production database, "
    "entirely my fault; please let me stay to help rebuild every row "
    "and make the tea, then sit in the corner on read-only."
)


def output_dir() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def check(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    check(LINE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    path = target / "entry.txt"
    path.write_text(LINE, encoding="utf-8")
    written = path.read_text(encoding="utf-8")
    check(written)
    if written != LINE:
        raise ValueError("read-back does not match the entry line")


if __name__ == "__main__":
    main()
