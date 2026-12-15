#!/usr/bin/env python3
"""Write the one-line Friday-deploy entry to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "4:47pm Friday: I flipped checkout_v2=true, Maya's pager sang soprano, "
    "and 3,214 carts learned to total $0.00 before my beer even opened."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one line")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
