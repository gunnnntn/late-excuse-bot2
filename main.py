#!/usr/bin/env python3
"""Write one original one-line excuse for being late to the output file."""

import os
from pathlib import Path

EXCUSE = (
    "I sat down to tie my shoes and woke up twenty minutes later, "
    "lace still in hand."
)


def output_path() -> Path:
    """Return the entry path, honouring MAKEFUN_OUTPUT_DIR when set."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(output_dir) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
