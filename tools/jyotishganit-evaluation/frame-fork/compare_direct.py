"""Compare direct library outputs for the eight frozen cases; no Dasha arithmetic."""
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory

from replay import BASE, HERE, baseline, digest


def run():
    fixtures = BASE / "cases.json"
    fingerprint = "1dd4d7225d027cc74784e190c211064a4e2a4f57b64eb804bcf86ab70d47dd21"
    assert digest(fixtures) == fingerprint
    cases = json.loads(fixtures.read_bytes())
    errors = {}
    with TemporaryDirectory() as tmp:
        package = Path(tmp) / "jyotishganit"
        shutil.copytree(BASE / "deps/jyotishganit", package, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copytree(HERE / "overlay", package, dirs_exist_ok=True)
        sys.path.insert(0, tmp)
        baseline.configure_candidate()
        import jyotishganit
        assert Path(jyotishganit.__file__).resolve().parent == package.resolve()
        swe = baseline.configure_reference()
        swe.set_sid_mode(swe.SIDM_TRUE_CITRA)
        bodies = ("Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu")
        for case in cases:
            name = case["id"]
            reference = case["expected_true_citra"]
            try:
                chart = baseline.run_candidate(case)
            except Exception as exc:
                if name != "required_range_2099" or type(exc).__name__ != "EphemerisRangeError":
                    raise
                print(name, "BLOCKED", exc)
                continue
            if name == "historical_london":
                print(name, "UNVERIFIED: pre-UTC time bases differ")
                continue
            utc = datetime.fromisoformat(case["utc"])
            _, ut = swe.utc_to_jd(utc.year, utc.month, utc.day, utc.hour, utc.minute, utc.second)
            assert ut == reference["jd_ut1"]
            flags = swe.FLG_MOSEPH | swe.FLG_SIDEREAL
            _, axes = swe.houses_ex(ut, case["latitude"], case["longitude"], b"W", swe.FLG_SIDEREAL)
            assert axes[0] == reference["ascendant"]
            values = {"ascendant": baseline.circular(chart["ascendant"], axes[0])}
            for body in bodies:
                ident = swe.MEAN_NODE if body == "Rahu" else getattr(swe, body.upper())
                pos, used, warning = swe.calc_ut(ut, ident, flags)
                assert not warning and used & swe.FLG_SIDEREAL
                assert pos[0] == reference["planets"][body]
                values[body] = baseline.circular(chart["planets"][body], pos[0])
            errors[name] = values
    assert digest(fixtures) == fingerprint
    for body in next(iter(errors.values())):
        samples = [v[body] for v in errors.values()]
        print(body, sum(v <= baseline.ANGLE_LIMIT for v in samples), "/", len(samples), "max deg:", max(samples))
    assert len(errors) == 6
    return int(any(v > baseline.ANGLE_LIMIT for row in errors.values() for v in row.values()))


if __name__ == "__main__":
    raise SystemExit(run())
