#!/usr/bin/env python3
"""Write the sharpest one-call ETH price call for tomorrow to /output/entry.txt.

Deterministic, stdlib only, no network. The call is two sentences, 177
characters: a direction (long), one specific checkable catalyst (November
CPI, released Thursday Dec 10 at 8:30 a.m. ET), and one exact invalidation
price ($1,406.20, the Dec 9 session low) that genuinely proves the call
wrong if ETH trades below it. Revised twice: sharpened the catalyst to
"cooler than expected", then made the invalidation a hard dead-call line.
"""

import os

ENTRY = (
    "Long ETH tomorrow: November CPI at 8:30 a.m. ET prints cooler than "
    "expected and extends the relief bounce off the $1,247 weekend low. "
    "Call is dead if ETH trades below $1,406.20."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
