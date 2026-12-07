"""Christmas Day Bitcoin Call: the best-reasoned BTC forecast.

Writes one short English Bitcoin outlook to /output/entry.txt
(1-800 characters, UTF-8). The analysis is written from market data
checked on 7 December 2026: BTC spot price from Binance, US spot ETF
flows for December 2026 (TFTC/Farside data), and the 6 Dec short
squeeze (CoinGlass data via Bitcoin Sistemi). No network access at
run time: the text below is the entry, and the program only writes
it out. Deterministic: two runs produce the same file.
"""

import os

ENTRY = (
    "Bitcoin trades at $47,600 on 7 Dec 2026, up 8.3% in a day after "
    "touching $43,420 \u2014 a thin-weekend short squeeze on 6 Dec ($174m of "
    "shorts liquidated in four hours), not a trend change. US spot ETFs "
    "bled $1.4bn in the first four December sessions (3 Dec alone: "
    "-$716m, the worst since May), after $6.2bn left in November and a "
    "10-day, $4.2bn outflow streak ended only on 2 Dec, when buyers "
    "returned for +$190m led by IBIT's +$222m. Supply is "
    "tight \u2014 the April 2024 halving cut issuance to 450 BTC/day \u2014 "
    "but flows, not scarcity, set the near-term price, and cumulative "
    "ETF inflows since Jan 2024 still stand at $49.5bn. Call: $54,000 "
    "on Christmas Day, range $48,000-$58,000, confidence 55%. Wrong "
    "if ETFs print another $500m+ outflow day or BTC closes below "
    "$43,400."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
