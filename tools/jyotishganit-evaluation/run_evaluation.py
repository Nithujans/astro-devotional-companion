"""Isolated accuracy evaluation. No ASTRO production imports or engine changes."""

import argparse
import hashlib
import importlib.metadata
import json
import math
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "deps"))

SIGNS = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo", "Libra",
         "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]
LORDS = ["Ketu", "Venus", "Sun", "Moon", "Mars", "Rahu", "Jupiter", "Saturn", "Mercury"]
YEARS = dict(zip(LORDS, [7, 20, 6, 10, 7, 18, 16, 19, 17]))
YEAR_DAYS = 365.25636
ANGLE_LIMIT = 0.01


def save(name, value):
    (ROOT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False, default=str) + "\n", encoding="utf-8")


def circular(a, b):
    return abs((float(a) - float(b) + 180) % 360 - 180)


def sign(longitude):
    return SIGNS[int(longitude % 360 // 30)]


def navamsa(longitude):
    return SIGNS[int((longitude % 360) / (10 / 3)) % 12]


def configure_reference():
    import swisseph as swe
    swe.set_ephe_path(str(ROOT / "data"))
    return swe


def reference_positions(instant, latitude, longitude, mode):
    swe = configure_reference()
    swe.set_sid_mode(mode)
    utc = instant.astimezone(timezone.utc)
    seconds = utc.second + utc.microsecond / 1e6
    jd_tt, jd_ut1 = swe.utc_to_jd(utc.year, utc.month, utc.day, utc.hour, utc.minute, seconds)
    _, angles = swe.houses_ex(jd_ut1, latitude, longitude, b"W", swe.FLG_SIDEREAL)
    ids = {"Sun": swe.SUN, "Moon": swe.MOON, "Mars": swe.MARS, "Mercury": swe.MERCURY,
           "Jupiter": swe.JUPITER, "Venus": swe.VENUS, "Saturn": swe.SATURN, "Rahu": swe.MEAN_NODE}
    planets = {}
    flags = {}
    for body, identifier in ids.items():
        position, returned, warning = swe.calc_ut(jd_ut1, identifier, swe.FLG_MOSEPH | swe.FLG_SIDEREAL)
        if warning:
            raise RuntimeError(warning)
        planets[body] = position[0]
        flags[body] = returned
    planets["Ketu"] = (planets["Rahu"] + 180) % 360
    moon = planets["Moon"]
    nakshatra = int(moon / (40 / 3)) + 1
    pada = int((moon % (40 / 3)) / (10 / 3)) + 1
    return {
        "utc": utc.isoformat(), "jd_tt": jd_tt, "jd_ut1": jd_ut1,
        "reference": "Swiss Ephemeris " + swe.version + "; Moshier; geocentric apparent; whole-sign; mode " + str(mode),
        "ascendant": angles[0], "ascendant_sign": sign(angles[0]),
        "moon_nakshatra": nakshatra, "moon_pada": pada,
        "planets": planets, "return_flags": flags,
        "d9_ascendant": navamsa(angles[0]),
        "d9_planets": {body: navamsa(value) for body, value in planets.items()},
        "tithi": int(((moon - planets["Sun"]) % 360) / 12) + 1,
    }


def reference_dates(moon_longitude, local_birth):
    """Independent arithmetic oracle, fixed sidereal year; not an external Kundli snapshot."""
    nakshatra_span = 40 / 3
    star = int(moon_longitude / nakshatra_span)
    fraction_elapsed = (moon_longitude - star * nakshatra_span) / nakshatra_span
    lord = LORDS[star % 9]
    start = local_birth - timedelta(days=YEARS[lord] * YEAR_DAYS * fraction_elapsed)
    periods = []
    for offset in range(9):
        current = LORDS[(star + offset) % 9]
        end = start + timedelta(days=YEARS[current] * YEAR_DAYS)
        periods.append({"lord": current, "start": start.isoformat(), "end": end.isoformat()})
        start = end
    return periods


def freeze_cases():
    """Locate boundaries using only the independent engine, then freeze expectations."""
    from zoneinfo import ZoneInfo, reset_tzpath
    reset_tzpath([str(ROOT / "deps/tzdata/zoneinfo")])
    swe = configure_reference()
    latitude, longitude = 28.6139, 77.2090
    ordinary = datetime(2025, 6, 15, 10, 30, tzinfo=ZoneInfo("Asia/Kolkata"))
    inputs = [("ordinary", ordinary, latitude, longitude, "Asia/Kolkata")]
    for key, span in [("ascendant", 30), ("Moon", 40 / 3)]:
        def segment(instant):
            values = reference_positions(instant, latitude, longitude, swe.SIDM_TRUE_CITRA)
            value = values["ascendant"] if key == "ascendant" else values["planets"]["Moon"]
            return int(value / span)
        left = ordinary
        initial = segment(left)
        right = left + timedelta(minutes=10)
        while segment(right) == initial:
            left, right = right, right + timedelta(minutes=10)
        while (right - left).total_seconds() > 0.01:
            middle = left + (right - left) / 2
            if segment(middle) == initial:
                left = middle
            else:
                right = middle
        crossing = right.replace(microsecond=0)
        for label, displacement in [("before", -60), ("after", 60)]:
            inputs.append((key.lower() + "_" + label, crossing + timedelta(seconds=displacement), latitude, longitude, "Asia/Kolkata"))
    historical = datetime(1945, 7, 1, 12, tzinfo=ZoneInfo("Europe/London"))
    assert historical.utcoffset() == timedelta(hours=2)
    inputs.append(("historical_london", historical, 51.5074, -0.1278, "Europe/London"))
    colombo = datetime(2003, 7, 12, 17, 45, tzinfo=ZoneInfo("Asia/Colombo"))
    assert colombo.utcoffset() == timedelta(hours=6)
    inputs.append(("historical_colombo", colombo, 6.9271, 79.8612, "Asia/Colombo"))
    inputs.append(("required_range_2099", datetime(2099, 6, 15, 10, 30, tzinfo=ZoneInfo("Asia/Kolkata")), latitude, longitude, "Asia/Kolkata"))
    cases = []
    for name, local, lat, lon, zone in inputs:
        true_citra = reference_positions(local, lat, lon, swe.SIDM_TRUE_CITRA)
        lahiri = reference_positions(local, lat, lon, swe.SIDM_LAHIRI)
        birth = local.replace(tzinfo=None)
        cases.append({"id": name, "synthetic": True, "local": birth.isoformat(), "zone": zone,
                      "offset_hours": local.utcoffset().total_seconds() / 3600,
                      "latitude": lat, "longitude": lon, "utc": local.astimezone(timezone.utc).isoformat(),
                      "expected_true_citra": true_citra, "expected_lahiri": lahiri,
                      "fixed_year_dasha_oracle": reference_dates(true_citra["planets"]["Moon"], birth)})
    save("cases.json", cases)
    print("Frozen", len(cases), "synthetic cases and independent expected values before candidate batch execution.")


def configure_candidate():
    os.environ["LOCALAPPDATA"] = str(ROOT / "cache")
    from skyfield.api import load, load_file, Loader
    load.directory = str(ROOT / "data")
    import jyotishganit.core.astronomical as astronomical
    astronomical._ts = Loader(str(ROOT / "data")).timescale(builtin=True)
    astronomical._eph = load_file(str(ROOT / "data/de421.bsp"))
    # Data-location seeding only. Candidate numerical functions are unchanged.
    import skyfield.iokit
    def no_download(*args, **kwargs):
        raise RuntimeError("Evaluation is offline. Required data must be pre-fetched and hashed.")
    skyfield.iokit.download = no_download
    return astronomical


def run_candidate(case):
    from jyotishganit import calculate_birth_chart, get_birth_chart_json
    from jyotishganit.core.constants import NAKSHATRAS, TITHI_NAMES
    birth = datetime.fromisoformat(case["local"])
    chart = calculate_birth_chart(birth, case["latitude"], case["longitude"], case["offset_hours"], name="SYNTHETIC " + case["id"])
    first = chart.d1_chart.houses[0]
    planets = {p.celestial_body: p for p in chart.d1_chart.planets}
    d9 = chart.divisional_charts["d9"]
    periods = [{"lord": lord, "start": value["start"].isoformat(), "end": value["end"].isoformat()}
               for lord, value in chart.dashas.all["mahadashas"].items()]
    return {
        "ascendant": SIGNS.index(first.sign) * 30 + float(first.sign_degrees),
        "ascendant_sign": first.sign, "ayanamsa_name": chart.ayanamsa.name,
        "ayanamsa_value": float(chart.ayanamsa.value),
        "moon_nakshatra": NAKSHATRAS.index(planets["Moon"].nakshatra) + 1,
        "moon_pada": planets["Moon"].pada,
        "panchanga_nakshatra": NAKSHATRAS.index(chart.panchanga.nakshatra) + 1,
        "planets": {name: SIGNS.index(p.sign) * 30 + float(p.sign_degrees) for name, p in planets.items()},
        "houses": {name: p.house for name, p in planets.items()},
        "d9_ascendant": d9.ascendant.sign,
        "d9_planets": {p.celestial_body: p.sign for h in d9.houses for p in h.occupants},
        "tithi": TITHI_NAMES.index(chart.panchanga.tithi) + 1,
        "dashas": periods, "serialized_birth": chart.person.to_dict()["birthDate"],
        "raw": get_birth_chart_json(chart),
    }


def evaluate():
    configure_candidate()
    cases = json.loads((ROOT / "cases.json").read_text(encoding="utf-8"))
    rows, outputs = [], {}
    def add(case, feature, expected, actual, difference=None, limit=None, forced=None, note=""):
        passed = expected == actual if limit is None else difference <= limit
        if case == "historical_london" and not feature.startswith(("serialized", "ASTRO_calendar", "external_dasha", "ASTRO_Lahiri")):
            forced = "UNVERIFIED"
            note += " Pre-UTC time bases differ: Swiss treats 1945 civil UT as UT1; Skyfield uses a proleptic UTC construction. Measured UT1 difference 14.897 seconds."
        rows.append({"case": case, "feature": feature, "expected": expected, "actual": actual,
                     "difference": difference, "tolerance": limit,
                     "status": forced or ("PASS" if passed else "FAIL"), "note": note})
    for case in cases:
        name, ref = case["id"], case["expected_true_citra"]
        try:
            actual = run_candidate(case)
        except Exception as error:
            outputs[name] = {"error": repr(error)}
            add(name, "normal_entry_point", "supported birth chart", repr(error), forced="FAIL")
            for feature in ["D1_ascendant", "Moon_nakshatra_pada", "D9", "tithi", "dasha_dates"]:
                add(name, feature, ref, None, forced="UNVERIFIED", note="Normal entry point raised an exception.")
            continue
        outputs[name] = actual
        add(name, "D1_ascendant_sign", ref["ascendant_sign"], actual["ascendant_sign"])
        add(name, "D1_ascendant_degrees", ref["ascendant"], actual["ascendant"], circular(ref["ascendant"], actual["ascendant"]), ANGLE_LIMIT)
        for feature, expected_key, actual_key in [("Moon_nakshatra", "moon_nakshatra", "moon_nakshatra"),
                                                  ("Moon_pada", "moon_pada", "moon_pada"),
                                                  ("Panchanga_nakshatra", "moon_nakshatra", "panchanga_nakshatra"),
                                                  ("D9_ascendant", "d9_ascendant", "d9_ascendant"),
                                                  ("tithi", "tithi", "tithi")]:
            add(name, feature, ref[expected_key], actual[actual_key])
        for body, expected in ref["planets"].items():
            measured = actual["planets"][body]
            add(name, "D1_longitude_" + body, expected, measured, circular(expected, measured), ANGLE_LIMIT)
            add(name, "D9_" + body, ref["d9_planets"][body], actual["d9_planets"][body])
            expected_house = (SIGNS.index(sign(expected)) - SIGNS.index(ref["ascendant_sign"])) % 12 + 1
            add(name, "whole_sign_house_" + body, expected_house, actual["houses"][body])
        for index, (expected, measured) in enumerate(zip(case["fixed_year_dasha_oracle"], actual["dashas"])):
            add(name, "dasha_lord_" + str(index), expected["lord"], measured["lord"])
            for field in ["start", "end"]:
                ex_date, ac_date = datetime.fromisoformat(expected[field]), datetime.fromisoformat(measured[field])
                delta_days = abs((ac_date - ex_date).total_seconds()) / 86400
                add(name, "dasha_" + str(index) + "_" + field + "_date", ex_date.date().isoformat(), ac_date.date().isoformat(),
                    delta_days, None, note="Swiss/Moshier Moon plus independently coded fixed-year arithmetic oracle. External Kundli date validation remains UNVERIFIED.")
        add(name, "external_dasha_date_reference", "matching independent Kundli date output", None, forced="UNVERIFIED",
            note="No matching external Kundli date snapshot was obtained; the arithmetic oracle is identified separately.")
        for index in range(1, len(actual["dashas"])):
            previous = datetime.fromisoformat(actual["dashas"][index-1]["end"])
            measured = datetime.fromisoformat(actual["dashas"][index]["end"])
            expected = previous.replace(year=previous.year + YEARS[actual["dashas"][index]["lord"]])
            add(name, "ASTRO_calendar_year_end_" + str(index), expected.date().isoformat(), measured.date().isoformat(),
                abs((measured - expected).total_seconds()) / 86400)
        utc = datetime.fromisoformat(case["utc"])
        serialized = datetime.fromisoformat(actual["serialized_birth"])
        add(name, "serialized_UTC_birth", utc.isoformat(), serialized.isoformat(), abs((serialized - utc).total_seconds()), 0)
        lahiri = case["expected_lahiri"]
        add(name, "ASTRO_Lahiri_ascendant", lahiri["ascendant"], actual["ascendant"], circular(lahiri["ascendant"], actual["ascendant"]),
            ANGLE_LIMIT, forced="UNVERIFIED", note="Candidate True Chitra Paksha and required Lahiri are different conventions.")
    save("raw-outputs.json", outputs)
    save("results.json", rows)
    counts = {status: sum(r["status"] == status for r in rows) for status in ["PASS", "FAIL", "UNVERIFIED"]}
    print(json.dumps(counts))
    return outputs, rows


def snapshot():
    versions = {d.metadata["Name"]: d.version for d in importlib.metadata.distributions(path=[str(ROOT / "deps")])}
    (ROOT / "requirements-evaluation.txt").write_text("\n".join(f"{name}=={version}" for name, version in sorted(versions.items())) + "\n")
    files = [p for p in (ROOT / "data").iterdir() if p.is_file()]
    files += list((ROOT / "deps/jyotishganit").rglob("*.py"))
    files += list((ROOT / "deps/skyfield/data").glob("*.npz"))
    files += [ROOT / "PROTOCOL.md", ROOT / "cases.json"]
    hashes = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    save("environment.json", {"python": sys.version, "packages": versions, "sha256": hashes})
    license_path = ROOT / "deps/jyotishganit-0.1.7.dist-info/licenses/LICENSE"
    (ROOT / "JYOTISHGANIT-MIT-LICENSE.txt").write_bytes(license_path.read_bytes())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--freeze-reference", action="store_true")
    parser.add_argument("--repeat", action="store_true")
    args = parser.parse_args()
    if args.freeze_reference:
        freeze_cases()
    else:
        snapshot()
        outputs, results = evaluate()
        if args.repeat:
            second_outputs, second_results = evaluate()
            static = lambda values: {key: {k: v for k, v in value.items() if k != "raw"} for key, value in values.items()}
            assert static(outputs) == static(second_outputs), "Numerical replay changed"
            assert results == second_results, "Comparison replay changed"
            print("PASS: repeated numerical values and comparison rows are identical.")
        raise SystemExit(1 if any(row["status"] != "PASS" for row in results) else 0)
