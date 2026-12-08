#!/usr/bin/env python3
"""Christmas Day Bitcoin Call — make.fun entry (v2, corrected).

Writes the final BTC outlook and Christmas Day 2026 price call to
/output/entry.txt. The call: $52,000 on Christmas Day, range
$44,000-$56,000, confidence 55%, invalidated on a daily close below
$42,800.

Corrections vs v1: the rebound from the $40,800 low is 15% (to ~$47,000),
not 19%; the FOMC hike is priced at CME FedWatch above 94%, not 97%.
Adds the quantum-fears-easing driver (BlackRock and Fidelity backing a
post-quantum plan).
"""

from pathlib import Path

CALL = (
    "Bitcoin sits near $47,000 on 8 December, up 15% from its 5 December "
    "low of $40,800 \u2014 the lowest in almost three years \u2014 after a "
    "brutal month: down 37% in 30 days, a record $6.2B November ETF "
    "outflow, and $1.8B more in the week to 4 December. The washout looks "
    "spent: the 13.9% crash on 4 December ranked only the 27th-biggest ETF "
    "outflow day, so forced selling set the low. Quantum fears are easing, "
    "with BlackRock and Fidelity backing a post-quantum plan. The 9 "
    "December FOMC hike is priced in (CME FedWatch above 94%); after "
    "September\u2019s hike BTC rose 11.7% in a week. Once the hike passes, "
    "the path of least resistance into 25 December is up. Call: $52,000 "
    "on Christmas Day, range $44,000\u2013$56,000, confidence 55%. Wrong "
    "on a daily close below $42,800 \u2014 then $40,800 retests and the "
    "call fails."
)

OUTPUT_PATH = Path("/output/entry.txt")


def validate_call(text: str) -> None:
    """Enforce the bounty gate: the final call must be 1–800 characters
    and carry real content, not just whitespace."""
    if not text.strip():
        raise ValueError("call text must not be whitespace-only")
    if not 1 <= len(text) <= 800:
        raise ValueError(f"call text is {len(text)} characters; gate is 1-800")


def write_entry(path: Path, text: str) -> int:
    """Write the final call text to *path*, creating parents as needed.

    Validates the 1–800 character gate first. Returns the number of
    characters in the call text itself (excluding the trailing newline).
    """
    validate_call(text)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    return len(text)


def main() -> None:
    chars = write_entry(OUTPUT_PATH, CALL)
    print(f"Wrote {chars} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
