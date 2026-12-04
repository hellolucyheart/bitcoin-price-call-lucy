"""Bitcoin Price Call: One Number, One Case — entry program.

Writes one short Bitcoin price forecast to /output/entry.txt: a specific
BTC/USD price for 21:00 WIB (14:00 UTC) on 5 December 2026, plus the
reasoning behind that number and what would prove the call wrong.

The call: $55,500. Bitcoin plunged to $50,730 on 3 December 2026 on
quantum-computing panic after the NSA's post-quantum warning — a story
about the future, not a change in Bitcoin's code — and already bounced
7% off that low. Spot-ETF flows turned: IBIT inflows ended a record
$4.18B outflow streak. With the panic fading, the next magnet is the
broken 21 November floor at $55,501, so the bounce reaches $55,500 by
21:00 WIB on 5 December. A break back below $50,730 kills the case.
"""

import os
import sys

MAX_CHARS = 280

FORECAST = (
    "BTC $55,500 at 21:00 WIB, 5 Dec 2026. Dec 3's plunge to $50,730 was "
    "quantum panic, not a change in Bitcoin's code; it already bounced 7% "
    "off the low, IBIT inflows ended a $4.18B ETF outflow streak. Next "
    "magnet: the broken 21 Nov floor at $55,501. Dead if $50,730 breaks."
)


def validate(forecast: str) -> str:
    """Return the forecast, or raise if it breaks the gate's limits."""
    text = forecast.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "$55,500" not in text or "5 Dec" not in text or "21:00" not in text:
        raise ValueError("entry must name a definite price and the 5 Dec 21:00 hour")
    if "Dead if" not in text:
        raise ValueError("entry must name what would prove the call wrong")
    return text


def main() -> int:
    try:
        forecast = validate(FORECAST)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(forecast)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
