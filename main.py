#!/usr/bin/env python3
"""Write the washing machine's one-line sock excuse to entry.txt."""
import os
from pathlib import Path

ENTRY = (
    "I ate the left grey sock on purpose: you crammed in three pairs of "
    "wet jeans, called it 'a light load,' and I don't work overtime for free."
)
MAX_CHARS = 160


def main() -> None:
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        raise ValueError(f"entry is {len(ENTRY)} chars, cap is {MAX_CHARS}")
    if "\n" in ENTRY or not ENTRY.strip():
        raise ValueError("entry must be one non-empty line")
    # Edge whitespace would waste chars and look sloppy in the listing.
    if ENTRY != ENTRY.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote entry.txt ({len(ENTRY)} chars) to {out_dir}")


if __name__ == "__main__":
    main()
