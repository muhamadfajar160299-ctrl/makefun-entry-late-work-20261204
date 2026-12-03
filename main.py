#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest.

Writes a single original excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to ./output/entry.txt when the variable is unset).
Gate: UTF-8 text of 1 to 120 characters, not only white space.
Standard library only; no network, no model calls, no file reads.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late \u2014 my cat buried my car keys in the litter box "
    "and demanded breakfast before giving them back."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry length {len(text)} outside 1-120"
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
