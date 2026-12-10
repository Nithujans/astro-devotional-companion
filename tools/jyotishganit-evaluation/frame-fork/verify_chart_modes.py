"""Verify modern IAE through the full chart, then replay the frozen control."""
import json
import shutil
import sys
from datetime import datetime
from decimal import Decimal, ROUND_HALF_EVEN
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from replay import BASE, HERE, baseline, digest


def verify():
    assert digest(BASE / "cases.json") == "1dd4d7225d027cc74784e190c211064a4e2a4f57b64eb804bcf86ab70d47dd21"
    with TemporaryDirectory() as tmp:
        package = Path(tmp) / "jyotishganit"
        shutil.copytree(BASE / "deps/jyotishganit", package, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copytree(HERE / "overlay", package, dirs_exist_ok=True)
        sys.path.insert(0, tmp)
        core = baseline.configure_candidate()
        from jyotishganit import calculate_birth_chart, main
        from jyotishganit.components import strengths
        assert Path(main.__file__).resolve().parent == package.resolve()
        for day, published in (("2024-01-01", "87087.1"), ("2025-05-01", "87159.7")):
            birth = datetime.fromisoformat(day + "T05:29:00")
            args = (birth, 28.6139, 77.209, 5.5)
            with (patch.object(core, "calculate_ayanamsa", side_effect=AssertionError("Spica fallback")),
                  patch.object(strengths, "calculate_ayanamsa", side_effect=AssertionError("strengths fallback")),
                  patch.object(main.panchanga, "create_panchanga", wraps=main.panchanga.create_panchanga) as pan,
                  patch.object(main.vimshottari, "calculate_vimshottari_dashas",
                               wraps=main.vimshottari.calculate_vimshottari_dashas) as periods,
                  patch.object(strengths, "compute_chestagbala", wraps=strengths.compute_chestagbala) as strength):
                chart = calculate_birth_chart(*args, ayanamsa_mode="modern_iae")
            assert chart.ayanamsa.name == "Modern IAE (2021 onward)"
            value = chart.ayanamsa.value
            assert all(call.call_args.args[-1] == value for call in (pan, periods, strength))
            actual = Decimal(str(value * 3600))
            assert actual.quantize(Decimal("0.1"), rounding=ROUND_HALF_EVEN) == Decimal(published)
            control = calculate_birth_chart(*args, ayanamsa_mode="true_citra")
            assert control.ayanamsa.name == "True Chitra Paksha"
            shift = control.ayanamsa.value - value
            assert abs(shift) > 1e-6
            for old, new in zip(control.d1_chart.planets, chart.d1_chart.planets, strict=True):
                assert old.celestial_body == new.celestial_body
                old_lon = baseline.SIGNS.index(old.sign) * 30 + old.sign_degrees
                new_lon = baseline.SIGNS.index(new.sign) * 30 + new.sign_degrees
                assert baseline.circular(old_lon + shift, new_lon) < 1e-5
            print(day, "true arcsec:", actual, "residual:", actual - Decimal(published), "PASS")
        try:
            calculate_birth_chart(*args, ayanamsa_mode="historical_lahiri")
        except ValueError as exc:
            assert "Unsupported ayanamsa mode" in str(exc)
        else:
            raise AssertionError("Unsupported mode accepted")
        # The comparator reads previously frozen reference values and performs no Swiss calls.
        with patch.object(baseline, "save"):
            _, rows = baseline.evaluate()
        assert rows == json.loads((HERE / "results.json").read_bytes())
        assert "swisseph" not in sys.modules
        print("Default True Citra comparison rows identical:", len(rows))


if __name__ == "__main__":
    verify()
