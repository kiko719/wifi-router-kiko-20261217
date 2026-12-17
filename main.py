#!/usr/bin/env python3
"""Wi-Fi Router Confesses: one line from a router tired of being the backup plan."""

import os
from pathlib import Path

CONFESSION = (
    "I cut out every night because your phone keeps sneaking off to mobile data, "
    "and I refuse to be anyone's backup plan."
)


MAX_CHARS = 280


def validate(line: str) -> str:
    if "\n" in line or "\r" in line:
        raise ValueError("confession must be a single line")
    if not line.strip():
        raise ValueError("confession must not be blank")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"confession is {len(line)} chars, limit is {MAX_CHARS}")
    return line


def main() -> None:
    line = validate(CONFESSION)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
