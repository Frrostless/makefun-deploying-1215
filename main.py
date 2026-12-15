"""Writes the Friday-deploy line for the make.fun bounty."""

import os
from pathlib import Path

# The entry: a named witness, a clock pair, and a quiet second beat.
ENTRY = 'I called it "a tiny change" 6 times in standup; by Sunday the phrase needed its own postmortem and a lawyer.'

assert 1 <= len(ENTRY) <= 140, len(ENTRY)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
