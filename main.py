#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt answering: a year
from today, will gold or Bitcoin be the better store of value, and why?
Pure Python standard library only.
"""

import os

LINE = (
    "Bitcoin: issuance trails gold's ~1.6% mine growth as ETF demand "
    "chases a fixed 21M cap \u2014 unless rising real yields let "
    "volatility win."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line is {len(LINE)} chars, gate is 1-140"
    assert LINE.strip() == LINE and "\n" not in LINE, "must be one line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
