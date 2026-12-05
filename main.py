#!/usr/bin/env python3.13
"""The Excuse You Blurt Out After Wiping Production.

Writes one blurted excuse line to /output/entry.txt.
Gate: UTF-8 text, 1-140 characters, not only whitespace.
"""

import os
from pathlib import Path

# The excuse: a panicked misreading of DROP TABLE, followed by the
# dawning horror that there was no separate backup server to visit --
# the "backup server" and the person who dropped the table are one.
EXCUSE = (
    "I thought DROP was short for 'drop by and say hi to the backup server.' "
    "The backup server, it turns out, was also me."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    print(f"wrote {len(EXCUSE)} chars to {target}")


if __name__ == "__main__":
    main()
