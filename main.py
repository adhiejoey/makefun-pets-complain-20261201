"""Pets Complain entry runner.

Reads the one-line entry from entry.txt next to this script and writes it
byte-identical to $MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
"""

import os
import sys
from pathlib import Path

MAX_ENTRY_LENGTH = 140


def validate_entry(text: str) -> str | None:
    """Return a specific error message if the entry fails the gate, else None."""
    if not text.strip():
        return "entry is blank or only whitespace"
    if len(text) < 1:
        return "entry is empty"
    if len(text) > MAX_ENTRY_LENGTH:
        return (
            f"entry is {len(text)} characters, over the "
            f"{MAX_ENTRY_LENGTH}-character limit"
        )
    return None


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.txt"
    try:
        text = source.read_text(encoding="utf-8")
    except FileNotFoundError:
        print("entry.txt not found next to main.py", file=sys.stderr)
        return 1
    error = validate_entry(text)
    if error is not None:
        print(f"entry gate failed: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
