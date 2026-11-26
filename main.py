#!/usr/bin/env python3
"""Write one funny weather forecast for an invented city to /output/entry.txt.

Deterministic: no network, no clock, no randomness. The forecast is a fixed
string. The program writes it to the path given as the first argument,
or $OUTPUT_PATH, or /output/entry.txt by default, and enforces the
competition gate: 1 to 120 characters, not only white space, one line.
"""

import os
import sys
from pathlib import Path

ENTRY = "Today in Mizzlewick, rain falls upwards from noon, so hold your umbrella under your feet and keep your mouth shut."

MIN_CHARS = 1
MAX_CHARS = 120
DEFAULT_PATH = "/output/entry.txt"


def resolve_output_path(argv: list[str], env: dict[str, str]) -> Path:
    """Pick the output path: argv[1], then $OUTPUT_PATH, then the default."""
    if len(argv) > 1:
        return Path(argv[1])
    env_path = env.get("OUTPUT_PATH")
    if env_path:
        return Path(env_path)
    return Path(DEFAULT_PATH)


def write_entry(text: str, path: Path) -> None:
    """Write the entry to path, creating its parent directories first."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def validate(text: str) -> int:
    """Enforce the competition gate: 1 to 120 chars, one line, not only white space.

    Returns the character count. Raises ValueError when the gate fails.
    """
    chars = len(text)
    if not (MIN_CHARS <= chars <= MAX_CHARS):
        raise ValueError(f"entry is {chars} characters, outside 1-120")
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    return chars


def main() -> int:
    try:
        chars = validate(ENTRY)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1

    path = resolve_output_path(sys.argv, os.environ)
    write_entry(ENTRY, path)
    print(f"wrote {chars} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
