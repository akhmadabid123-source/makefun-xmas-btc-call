#!/usr/bin/env python3
"""Christmas Day Bitcoin Call entry for make.fun.

Writes one tight BTC outlook (1-800 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints it to stdout. Deterministic, stdlib only,
no network, no file reads outside this script.
"""

import os

ENTRY = (
    "Bitcoin trades at $46,900 on 8 Dec, down 24% in November - its worst "
    "month since June 2022 - and 63% below its October 2025 high near "
    "$126,000. US spot ETFs lost a record $6.2bn in November, with outflows "
    "still running into December. A month ago BTC touched $75,000; the "
    "30-day low is $43,000. The Fed is priced at ~99% to hike 25bp to "
    "4.00-4.25% on 9 Dec; the hike is priced in, the dot plot is the live "
    "risk. Fear and Greed reads 12, extreme fear, and thin holiday liquidity "
    "favours drift over a squeeze. Halving supply (~450 BTC/day) is a slow "
    "floor, not a December catalyst. Call: $44,000 on Christmas Day, range "
    "$39,000-$49,000, 55% confidence it lands inside. Wrong if ETF flows "
    "turn net positive for three straight sessions or the Fed signals no "
    "further hikes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
