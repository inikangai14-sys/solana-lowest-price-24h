#!/usr/bin/env python3
"""Solana lowest-price prediction entry for make.fun.

Writes one line to entry.txt: a single predicted lowest SOL price in
USD for the next 24 hours, plus a short reason.

The call: $57.40. SOL is sliding hard (down about 18% over the past
seven days, near $59.90 at build time, 24-hour low $58.68). Sellers
force the price through that twenty-four-hour low, stop-hunters pile
on below it, and the fifty-five line drags the low down.

Standard library only. No network, no input files, no third-party
packages. The line is a constant, so every run writes byte-identical
output. Honors MAKEFUN_OUTPUT_DIR when set, else /output.
"""

import os
from pathlib import Path

LINE = (
    "$57.40: sellers force SOL through the twenty-four-hour low, "
    "stop-hunters pile on, and the fifty-five line drags the low down."
)


def main() -> None:
    # Gate guard: the bounty only judges 1-180 character lines.
    assert 1 <= len(LINE) <= 180, f"entry line is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
