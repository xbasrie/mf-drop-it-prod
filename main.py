#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry.

Reads the one-line excuse from entry.txt next to this script and writes
it to /output/entry.txt, exactly as the bounty asks. The excuse itself
lives in entry.txt; this script only copies it out. Nothing else happens:
no network, no database, no cleanup of any kind.
"""
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = Path("/output/entry.txt")


def main() -> None:
    line = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    os.chmod(OUT, 0o644)


if __name__ == "__main__":
    main()
