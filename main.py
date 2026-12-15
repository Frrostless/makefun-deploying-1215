"""Writes the Friday-deploy line for the make.fun bounty."""

import os
from pathlib import Path

# The entry: a named witness, a clock pair, and a quiet second beat.
ENTRY = 'The change was 3 lines; the rollback plan was 47 steps, and step 1 was "find whoever wrote this," so I hid.'

assert 1 <= len(ENTRY) <= 140, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
