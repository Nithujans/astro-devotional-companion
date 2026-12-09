"""Evaluate the two frozen modern IAE rows offline; angles are in arcseconds."""
from datetime import datetime
from decimal import Decimal, ROUND_HALF_EVEN
from math import degrees
from pathlib import Path
import sys

BASE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE / "deps"))
from skyfield.api import Loader
from skyfield.nutationlib import iau2000a_radians


def evaluate():
    ts = Loader(str(BASE / "data")).timescale(builtin=True)
    rows = (
        ("2024-01-01T05:29:00+05:30", 24 * 3600 + 11 * 60 + Decimal("27.1")),
        ("2025-05-01T05:29:00+05:30", 24 * 3600 + 12 * 60 + Decimal("39.7")),
    )
    passed = True
    for civil, expected in rows:
        t = ts.from_datetime(datetime.fromisoformat(civil))
        T = ((t.whole - 2451545) + t.tt_fraction) / 36525
        mean = (23 * 3600 + 51 * 60 + 25.53
                + 5028.796195*T + 1.1054348*T**2 + 0.00007964*T**3
                - 0.00023857*T**4 - 0.0000000383*T**5)
        nutation, _ = iau2000a_radians(t)
        delta = degrees(nutation) * 3600 * (1 + (0.4697 - 2.7774*T)*1e-6)
        true = Decimal(str(mean + delta))
        rounded = true.quantize(Decimal("0.1"), rounding=ROUND_HALF_EVEN)
        matches = rounded == expected
        passed = passed and matches
        year, month, day, hour, minute, second = t.tt_calendar()
        print(civil, f"{year:04}-{month:02}-{day:02} {hour:02}:{minute:02}:{second:06.3f} TT",
              f"mean={mean:.9f} dpsi={delta:.9f} true={true} residual={true-expected:+.9f}",
              f"rounded={rounded} expected={expected}", "PASS" if matches else "FAIL")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(evaluate())
