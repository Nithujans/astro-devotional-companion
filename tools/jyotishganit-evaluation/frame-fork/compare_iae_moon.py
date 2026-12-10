"""Compare two preselected geocentric Moon exits from IAE 2025 pp. 373, 386."""
import shutil
import sys
from datetime import datetime, timedelta
from functools import cache
from pathlib import Path
from tempfile import TemporaryDirectory

from replay import BASE, HERE, baseline


def compare(chart_at, epoch, ordinal):
    target = ordinal * 48000  # Each Nakshatra spans 13 degrees 20 minutes.

    @cache
    def residual(offset):
        chart = chart_at(epoch + timedelta(seconds=offset), 23 + 11 / 60, 82.5, 5.5,
                         ayanamsa_mode="modern_iae")
        assert chart.ayanamsa.name == "Modern IAE (2021 onward)"
        moon = next(p for p in chart.d1_chart.planets if p.celestial_body == "Moon")
        longitude = 30 * baseline.SIGNS.index(moon.sign) + moon.sign_degrees
        return (longitude * 3600 - target + 648000) % 1296000 - 648000

    center = residual(0)
    angular = abs(center) <= baseline.ANGLE_LIMIT * 3600
    printed = residual(-3) <= 0 <= residual(3)
    low, high = -60, 60
    minute = residual(low) <= 0 <= residual(high)
    print(epoch, f"target={target} arcsec, residual={center:+.6f} arcsec")
    if minute:
        while high - low > 1:
            middle = (low + high) // 2
            if residual(middle) < 0:
                low = middle
            else:
                high = middle
        print(f"Crossing [{low:+d}, {high:+d}] seconds, residuals "
              f"{residual(low):+.6f}, {residual(high):+.6f} arcsec")
    print("0.01 degree:", angular, "nearest 0.1 minute:", printed, "one minute:", minute)
    return angular and printed and minute


def verify():
    events = [(datetime(2025, 5, 25, 11, 12, 24), 1),
              (datetime(2025, 5, 26, 8, 23, 42), 2)]
    with TemporaryDirectory() as tmp:
        package = Path(tmp) / "jyotishganit"
        shutil.copytree(BASE / "deps/jyotishganit", package, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copytree(HERE / "overlay", package, dirs_exist_ok=True)
        sys.path.insert(0, tmp)
        baseline.configure_candidate()
        from jyotishganit import calculate_birth_chart, main
        assert Path(main.__file__).resolve().parent == package.resolve()
        results = [compare(calculate_birth_chart, epoch, ordinal) for epoch, ordinal in events]
        assert "swisseph" not in sys.modules
        return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(verify())
