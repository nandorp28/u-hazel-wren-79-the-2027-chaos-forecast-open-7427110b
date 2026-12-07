#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — make.fun entry.

Writes one line (<=140 chars) forecasting how chaotic the 2027
economic crisis will be, to $MAKEFUN_OUTPUT_DIR/entry.txt.
No network, no secrets, no input files.
"""

import os

LINE = (
    "March 2027: the ATM outside my branch ran out at 9:04 a.m. "
    "The queue applauded the guard who taped up a sign: "
    "'No cash till Monday. Maybe.'"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry line must be 1-140 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
