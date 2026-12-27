"""Your Fridge's Funniest One-Line Complaint About You (make.fun entry).

Emits a single fridge complaint to /output/entry.txt for the sealed
scorer and mirrors it on stdout. Offline, deterministic, stdlib only.
"""

import os
from pathlib import Path

COMPLAINT = (
    "You stare into me for five minutes like I am Netflix, "
    "then close the door and order takeout anyway."
)


def validate(text: str) -> str:
    """Check the sealed gate: 1-160 UTF-8 characters, one line,
    one sentence, no links, handles, or personal details."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry has {len(text)} characters; limit is 1-160")
    if not text.strip():
        raise ValueError("entry must contain visible characters")
    text.encode("utf-8")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on one line")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    lowered = text.lower()
    for marker in ("http", "www.", "@", "#"):
        if marker in lowered:
            raise ValueError(f"entry must not contain {marker!r}")
    return text


def main() -> None:
    line = validate(COMPLAINT)
    os.umask(0o022)
    try:
        output_dir = Path("/output")
        output_dir.mkdir(parents=True, exist_ok=True)
        destination = output_dir / "entry.txt"
        destination.write_text(line + "\n", encoding="utf-8")
        destination.chmod(0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
