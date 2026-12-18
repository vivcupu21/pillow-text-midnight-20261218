"""Write the stored one-line entry to the grader output directory."""

import os
import sys
from pathlib import Path


def load_entry() -> bytes:
    source = Path(__file__).resolve().parent / "entry.txt"
    return source.read_bytes()


def validate(data: bytes) -> str:
    text = data.decode("utf-8")
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1 to 140 characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.endswith("."):
        raise ValueError("entry must end with a period")
    return text


def main() -> int:
    try:
        data = load_entry()
        validate(data)
    except (OSError, UnicodeDecodeError, ValueError) as error:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    # Byte-exact copy: no newline is added or removed.
    (output_dir / "entry.txt").write_bytes(data)
    return 0


if __name__ == "__main__":
    sys.exit(main())
