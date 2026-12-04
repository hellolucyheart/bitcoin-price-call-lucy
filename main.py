"""One Bitcoin price call, one case — entry program.

Prints nothing to stdout; it writes a single 270-character forecast to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt): BTC $55,500 at
21:00 WIB on 5 December 2026, the reasoning in one breath, and the level
that would kill the call.

Why that number: 3 December's crash to $50,730 was a quantum-computing
scare, not a change in Bitcoin itself, and the price already bounced 7%
off the low while IBIT inflows snapped a record $4.18B ETF outflow
streak. A fading panic bounces to the nearest broken floor — the
21 November floor at $55,501 — so the call is $55,500. Wrong if $50,730
breaks again.
"""

import os
import sys

CHAR_LIMIT = 280
PRICE_CALL = "$55,500"
DEADLINE_STAMP = "21:00 WIB, 5 Dec 2026"
KILL_LEVEL = "$50,730"

# The forecast, kept as pieces so no line runs long; joined exactly.
FORECAST_PIECES = [
    "BTC $55,500 at 21:00 WIB, 5 Dec 2026. ",
    "Dec 3's plunge to $50,730 was quantum panic, not a change in ",
    "Bitcoin's code; it already bounced 7% off the low, IBIT inflows ",
    "ended a $4.18B ETF outflow streak. Next magnet: the broken 21 Nov ",
    "floor at $55,501. Dead if $50,730 breaks.",
]


def build_forecast() -> str:
    """Join the pieces into the single forecast string."""
    return "".join(FORECAST_PIECES)


def check_entry(text: str) -> str:
    """Return the entry, or raise when it breaks the contest gate."""
    entry = text.strip()
    if not entry:
        raise ValueError("entry must not be blank")
    if len(entry) > CHAR_LIMIT:
        raise ValueError(
            f"entry must be 1-{CHAR_LIMIT} chars, got {len(entry)}"
        )
    for must in (PRICE_CALL, "5 Dec", "21:00", KILL_LEVEL, "$55,501"):
        if must not in entry:
            raise ValueError(f"entry must name {must}")
    if "Dead if" not in entry:
        raise ValueError("entry must say what would prove it wrong")
    return entry


def run() -> int:
    try:
        entry = check_entry(build_forecast())
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
