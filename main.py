#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun entry.

Writes the final BTC outlook and Christmas Day 2026 price call to
/output/entry.txt. The call: $52,000 on Christmas Day, range
$44,000-$56,000, confidence 55%, invalidated on a daily close below
$42,800.
"""

from pathlib import Path

CALL = (
    "Bitcoin trades near $47,800 on 8 December, up 19% from its 5 December "
    "low of $40,800 \u2014 the lowest in almost three years \u2014 after a "
    "brutal month: down 37% in 30 days, a record $6.2B November ETF "
    "outflow, and $1.8B more out in the week to 4 December. The washout "
    "looks exhausted: the 4 December crash, down 13.9%, saw only the "
    "27th-largest ETF outflow day, so forced selling set the low. The 9 "
    "December FOMC hike is priced in (CME FedWatch above 97%); after "
    "September's hike BTC gained 11.7% in a week. With the hike out of "
    "the way and redemptions slowing, the path of least resistance into "
    "25 December is up. Call: $52,000 on Christmas Day, range "
    "$44,000\u2013$56,000, confidence 55%. Wrong on a daily close below "
    "$42,800 \u2014 then $40,800 retests and the call fails."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(CALL + "\n", encoding="utf-8")
    print(f"Wrote {len(CALL)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
