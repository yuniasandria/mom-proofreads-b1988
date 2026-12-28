#!/usr/bin/env python3
"""One-line excuse contest entry writer."""
import os
import re
import sys
from pathlib import Path

LINE = "Sorry, your 9:12 'call Mom before the landlord does' found me showering; Mom's reading this over my wet shoulder."

MAX_LEN = 160

LINK_PATTERNS = (
    re.compile(r"(?:https?|ftp)://", re.IGNORECASE),
    re.compile(r"www\.", re.IGNORECASE),
    re.compile(r"\b[a-z0-9-]+\.(?:com|org|net|io|ly|co|gov|edu|app|dev|me|tv|info|biz|gg|xyz)\b", re.IGNORECASE),
    re.compile(r"\[[^\]]*\]\([^)]*\)"),  # markdown link
    re.compile(r"\bmailto:", re.IGNORECASE),
)
HANDLE_PATTERN = re.compile(r"@\w|(?:^|\s)@")
CONTROL_PATTERN = re.compile(r"[\x00-\x1f\x7f]")


def validate(line: str) -> None:
    """Reject anything that is not a single, plain, link-free contest line."""
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if not (1 <= len(line) <= MAX_LEN):
        raise ValueError(f"line length {len(line)} not in 1..{MAX_LEN}")
    if CONTROL_PATTERN.search(line):
        raise ValueError("line contains control characters or a newline")
    if line != line.strip():
        raise ValueError("line has leading or trailing whitespace")
    if HANDLE_PATTERN.search(line):
        raise ValueError("line contains an @ handle")
    for pattern in LINK_PATTERNS:
        if pattern.search(line):
            raise ValueError(f"line contains a link: {pattern.pattern!r}")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("ENTRY_OUT") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
