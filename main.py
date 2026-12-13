#!/usr/bin/env python3
"""btc-next-friday: write one line (<=160 chars) to /output/entry.txt.

Entry for the make.fun bounty "Bitcoin Next Friday: One Number, One
Reason": a single exact Bitcoin USD number for next Friday plus the
sharpest reason behind it. Deterministic; no network, no randomness.
"""

import os

LINE = (
    "BTC $46,850 Friday, Dec 18: after the Fed's Dec 9 hike, "
    "Thursday's expected BoE, ECB and BoJ hikes plus triple "
    "witching drain liquidity from a fear-7 tape."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
