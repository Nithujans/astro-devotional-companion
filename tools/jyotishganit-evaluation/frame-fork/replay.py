"""Replay the saved offline comparison with a temporary package fork."""
import hashlib
import json
import shutil
import sys
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
BASE = HERE.parent
sys.path.insert(0, str(BASE))
import run_evaluation as baseline


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_regressions(rows):
    by_key = {(r["case"], r["feature"]): r for r in rows}
    for case in ("moon_before", "moon_after", "ordinary"):
        for feature in ("Moon_nakshatra", "Moon_pada", "Panchanga_nakshatra",
                        "dasha_lord_0", "dasha_0_end_date"):
            row = by_key[case, feature]
            assert row["status"] == "PASS", (case, feature, row["expected"], row["actual"])


def run():
    cases = BASE / "cases.json"
    fixture_hash = "1dd4d7225d027cc74784e190c211064a4e2a4f57b64eb804bcf86ab70d47dd21"
    assert digest(cases) == fixture_hash
    manifest = json.loads((BASE / "environment.json").read_text(encoding="utf-8"))
    for name, expected in manifest["sha256"].items():
        assert digest(BASE / name.replace(chr(92), "/")) == expected, name
    assert (HERE / "LICENSE").read_bytes() == (BASE / "JYOTISHGANIT-MIT-LICENSE.txt").read_bytes()
    with TemporaryDirectory() as tmp:
        package = Path(tmp) / "jyotishganit"
        shutil.copytree(BASE / "deps/jyotishganit", package, ignore=shutil.ignore_patterns("__pycache__"))
        shutil.copytree(HERE / "overlay", package, dirs_exist_ok=True)
        sys.path.insert(0, tmp)
        baseline.configure_candidate()
        import jyotishganit
        assert Path(jyotishganit.__file__).resolve().parent == package.resolve()
        # Preserve baseline outputs. Only the comparison rows are needed for this replay.
        def save_rows(name, value):
            if name == "results.json":
                (HERE / name).write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")
        baseline.save = save_rows
        _, rows = baseline.evaluate()
        _, repeat = baseline.evaluate()
        assert rows == repeat, "Comparison replay differed"
        check_regressions(rows)
    assert digest(cases) == fixture_hash
    print("PASS: boundary and ordinary regressions; repeat rows identical; fixtures unchanged.")
    print("Remaining failures:", dict(Counter(r["feature"] for r in rows if r["status"] == "FAIL")))
    return int(any(r["status"] != "PASS" for r in rows))


if __name__ == "__main__":
    raise SystemExit(run())

