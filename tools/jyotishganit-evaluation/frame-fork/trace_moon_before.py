"""Trace one frozen synthetic transition without rewriting evaluation outputs."""
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from replay import BASE, HERE, baseline, digest


def trace():
    fixtures = BASE / "cases.json"
    fingerprint = digest(fixtures)
    assert fingerprint == "1dd4d7225d027cc74784e190c211064a4e2a4f57b64eb804bcf86ab70d47dd21"
    case = next(c for c in json.loads(fixtures.read_bytes()) if c["id"] == "moon_before")
    expected = case["fixed_year_dasha_oracle"]
    birth = datetime.fromisoformat(case["local"])
    reference = case["expected_true_citra"]["planets"]["Moon"]
    with TemporaryDirectory() as tmp:
        package = Path(tmp) / "jyotishganit"
        shutil.copytree(BASE / "deps/jyotishganit", package, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copytree(HERE / "overlay", package, dirs_exist_ok=True)
        sys.path.insert(0, tmp)
        baseline.configure_candidate()
        from jyotishganit.dasha import vimshottari as v
        assert Path(v.__file__).resolve().is_relative_to(package.resolve())
        original = v._get_moon_nakshatra_at_birth
        samples = []

        def observe(time, ayanamsa):
            def longitude(position):
                value = v_original_longitude(position)
                samples.append((value - ayanamsa) % 360)
                return value
            with patch.object(v, "get_ecliptic_longitude", longitude):
                index, remainder = original(time, ayanamsa)
            samples.append(remainder / (360 / 27))
            return index, remainder

        v_original_longitude = v.get_ecliptic_longitude
        with patch.object(v, "_get_moon_nakshatra_at_birth", observe):
            chart = baseline.run_candidate(case)
    measured, fraction = samples
    span = 40 / 3
    reference_fraction = (reference - int(reference / span) * span) / span
    assert baseline.reference_dates(reference, birth) == expected
    prediction = baseline.reference_dates(measured, birth)
    print("Reference / fork Moon (degrees):", repr(reference), repr(measured))
    print("Fork minus reference (arcseconds):", (measured - reference) * 3600)
    print("Reference / fork elapsed fraction:", repr(reference_fraction), repr(fraction))
    for idx, key in [(0, "start"), (0, "end"), (1, "end"), (2, "end"), (3, "start")]:
        actual = datetime.fromisoformat(chart["dashas"][idx][key])
        oracle = datetime.fromisoformat(expected[idx][key])
        control = datetime.fromisoformat(prediction[idx][key])
        assert abs((actual - control).total_seconds()) <= 0.000001
        print(expected[idx]["lord"], key, oracle.isoformat(), actual.isoformat(), actual - oracle)
    assert digest(fixtures) == fingerprint
    print("PASS: same-longitude arithmetic control within one microsecond; frozen fixture hash unchanged.")


if __name__ == "__main__":
    trace()

