"""Writes the Friday-deploy line for the make.fun bounty."""

import os
from pathlib import Path

# The entry: a named witness, a clock pair, and a quiet second beat.
ENTRY = 'Priya said "ship it, it\'s one flag" at 4:47; by 5:03 the flag had 2,000 users, my weekend had none, and Priya had gone quiet.'

assert 1 <= len(ENTRY) <= 140, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
