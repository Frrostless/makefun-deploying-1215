"""Writes the Friday-deploy line for the make.fun bounty."""

import os
from pathlib import Path

# The entry: a named witness, a clock pair, and a quiet second beat.
ENTRY = 'I packed a beach bag and a rollback script; only one got used, and my kids now call the laptop "the third parent."'

assert 1 <= len(ENTRY) <= 140, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
