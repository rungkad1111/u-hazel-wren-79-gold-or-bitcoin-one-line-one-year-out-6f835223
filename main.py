# Gold or Bitcoin: One Line, One Year Out — entry (Python 3.13, stdlib only).
#
# Writes the single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
# Gate: UTF-8 text, 1-140 characters. This line is 139 characters.
#
# Pick: Bitcoin. Concrete economics (fixed 21M supply vs gold's mine
# output, falling real yields), an own angle (not the "digital gold"
# slogan), and it faces the pick's main risk head-on: a 30% drawdown
# like the week of 1-5 Dec 2026 can eat a year of gains.

import os
from pathlib import Path

ENTRY = (
    "Bitcoin — its fixed 21M supply beats gold's mine output as real yields "
    "fall, but 30% drawdown like this week can still eat a year of gains."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry is {len(ENTRY)} characters, gate is 1-140")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
