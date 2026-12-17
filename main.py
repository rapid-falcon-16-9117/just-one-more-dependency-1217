"""Write the one-line excuse to the entry file."""

import os
from pathlib import Path

LINE = (
    "I only need is-odd: my other 847 packages can render, fetch, and "
    "authenticate, but none will tell me if 3 is odd, and at 2 a.m. "
    "neither will I."
)


def output_path() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    base = Path(configured) if configured else Path("/output")
    return base / "entry.txt"


def check_line(line: str) -> None:
    """Guard the competition gate: one line, 1-200 characters."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-200")
    if not line.strip():
        raise ValueError("entry must not be only white space")


def main() -> None:
    check_line(LINE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
