#!/usr/bin/env python3
"""Call the Bitcoin number — ronde 3 entry (Python stdlib only).

Writes one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt: a definite price number plus one sentence of reasoning.

Driver (chosen over miner-selling and stablecoin-drain variants — see
NOTES.md): Deribit's 8 December options expiry settles at 08:00 UTC, eight
hours after the called moment, with max pain at $47,500 (put/call 1.05);
dealers hedge toward the strike that pays option holders least, pinning
price just under that level.

Deterministic: the output is a fixed constant; every run writes identical
bytes. No network, no randomness, no clock, no environment input.
"""

import os

ENTRY = (
    "Bitcoin prints $47,400 at 00:00 UTC on 8 December 2026 because "
    "Deribit's 8 December expiry settles eight hours later with max pain "
    "at $47,500, and dealers hedge toward the strike that pays option "
    "holders least."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise ValueError(
            "entry must be 1-280 characters, got %d" % len(text)
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read-back check: a truncated or altered write must fail loudly
    # instead of silently shipping a broken entry to the gate.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text:
        raise ValueError("read-back mismatch: entry.txt does not match ENTRY")


if __name__ == "__main__":
    main()
