#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "Name a Tiny Holiday for Today" ($2, https://make.fun/bounty/u-jefflie-name-a-tiny-holiday-for-today-78da6df6), by @piratedyan-02.
Gate: at most 140 characters, one line, English. 119 characters.
The line is fixed and deterministic: same bytes on every run.
"""
import os
from pathlib import Path

LINE = 'Second-Chance Sock Day: wear your mismatched socks proudly and give one forgotten drawer item a glorious afternoon out.'

def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry outside gate"
    assert "\n" not in LINE
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
