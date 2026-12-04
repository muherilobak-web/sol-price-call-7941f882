#!/usr/bin/env python3
"""Entry program: SOL Tomorrow price call.

Writes a deterministic two-sentence Solana price call for tomorrow
to output/entry.txt. No network access, no environment input, no
randomness: the same bytes are written on every run.
"""

import os

ENTRY_TEXT = (
    "SOL menutup besok di $68, memantul dari titik terendah tujuh hari "
    "$63,20 setelah naik 1,86% saat Bitcoin jatuh 6% dalam 24 jam."
    " "
    "Penutupan harian di bawah $63,20 membatalkan call ini."
)


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
