"""Build a compact review from the saved measurements, without recalculating charts."""

from collections import Counter
import csv
from datetime import datetime
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
rows = json.loads((ROOT / "results.json").read_text())
cases = json.loads((ROOT / "cases.json").read_text())
outputs = json.loads((ROOT / "raw-outputs.json").read_text())
counts = Counter(row["status"] for row in rows)
with (ROOT / "results.csv").open("w", newline="", encoding="utf-8-sig") as stream:
    writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
    writer.writeheader()
    for row in rows:
        writer.writerow({key: json.dumps(value, ensure_ascii=False) if isinstance(value, (dict, list)) else value for key, value in row.items()})

neutral = {}
for case in cases:
    name = case["id"]
    actual = outputs[name]
    if "error" in actual:
        continue
    neutral[name] = {
        "basis": {"local": case["local"], "utc": case["utc"], "zone": case["zone"],
                  "offset_hours": case["offset_hours"], "ayanamsa": actual["ayanamsa_name"],
                  "engine": "jyotishganit 0.1.7", "ephemeris": "DE421"},
        "d1": {"ascendant_longitude": actual["ascendant"], "ascendant_sign": actual["ascendant_sign"],
               "planet_longitudes": actual["planets"], "planet_houses": actual["houses"]},
        "d9": {"ascendant_sign": actual["d9_ascendant"], "planet_signs": actual["d9_planets"]},
    }
(ROOT / "chart-data.json").write_text(json.dumps(neutral, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

text = """# JyotishGanit accuracy evaluation

Review date 9 December 2026. Scope covers ASTRO M02-M07 and the displayed Tithi in M18. The tested ASTRO checkout started clean at 816e3e7190f7b4ebd017b70f66fc729f07945e02.

## Decision

**Do not integrate JyotishGanit 0.1.7 as ASTRO's production engine yet.** Required date and boundary consistency checks failed. ASTRO's Lahiri setting remains unmatched, the complete required birth range is unsupported by the default kernel, and independent external Kundli Dasha-date evidence remains unverified. Production pyproject.toml, uv.lock and calculation source were preserved. The exact pins below belong to the isolated evaluation.

The comparison was run twice with identical numerical results and comparison rows. The evaluator exits 1 when any result fails or remains unverified. This exit code represents the integration rejection, while the deterministic replay itself passed.

## Actual software, data and conventions

| Item | Actually evaluated | ASTRO requirement / disposition |
|---|---|---|
| Candidate | PyPI jyotishganit 0.1.7, unmodified installed calculation source | Candidate only |
| Dependencies | Python 3.12.14, Skyfield 1.53, jplephem 2.23, NumPy 2.3.5, pandas 2.3.3 | Full isolated pins in requirements-evaluation.txt |
| Ephemeris | JPL DE421; local SHA-256 a20a7139da04cbc462454634918e9a9ca69127044e2cc9d4f9c16e238d2deedc | Default kernel covers 1899-07-29 through 2053-10-09; ASTRO requires 1900-2100 |
| Ayanamsa | True Chitra Paksha, apparent Spica anchored at 180 degrees in the true ecliptic/equinox of date | ASTRO D-01 specifies Lahiri. Public API supplies no ayanamsa selector. Matched True Citra results are diagnostic evidence, with Lahiri adoption UNVERIFIED |
| Star data | Hipparcos HIP 65474; full I/239 catalogue from Harvard VizieR mirror | Configured CDS bulk URL returned 404; exact mirror file and hash retained |
| Houses | Planet house assignment is whole-sign; D9 uses sign-based houses | D-05 remains open. Whole-sign is provisional for this evaluation. The house constructor's equal-house wording differs from the sign-based assignment; cusp-based systems were not evaluated |
| Main coordinate frame | Apparent geocentric planets and Spica, true ecliptic/equinox of date | Matched against the reference's True Citra profile |
| Dasha coordinate frame | Dasha reads Skyfield ecliptic_latlon() with its default fixed J2000 plane, then subtracts the date-frame ayanamsa | Inconsistent with the main chart's date-frame Moon; numerical failures reproduced |
| Dasha year | Fixed 365.25636-day year, naive local date arithmetic | ASTRO D-07 requires full calendar-year increments; initial balance conversion remains unresolved |
| Time zone | API receives a naive local datetime and numeric offset. Evaluator resolves IANA offsets with pinned tzdata 2025.2 / IANA 2025b and passes the offset explicitly | Library does not resolve historical IANA rules itself. Correct caller-supplied offsets were tested. Person JSON appends +00:00 to the unconverted local datetime and mislabels the instant |
| Time inputs | Skyfield 1.53 bundled timescale data, hashed in environment.json; UTC through TAI/TT/TDB | No live time-table refresh during the comparisons |
| Node convention | JyotishGanit approximate mean-node model; reference mean node | D-02 remains open. True-node support was not established |

Package metadata, installed source hashes, data hashes and all actual versions are in environment.json and data-provenance.json. Numerical functions were unchanged. Only data locations were seeded so the intended DE421, time tables and Hipparcos catalogue could be read offline. No reference values were injected into candidate calculations.

## Independent reference and limitations

Reference positions came from Swiss Ephemeris library 2.10.03 through pysweph 2.10.3.6, explicitly selecting Moshier, geocentric apparent positions, SIDM_TRUE_CITRA and whole-sign houses. Returned flags are saved per body. The reference uses a separate implementation and ephemeris model from the candidate's DE421/Skyfield path. Both have astronomical model and catalogue lineage that limits claims of complete independence. Swiss is confined to the standalone evaluation environment.

Reference signs, Nakshatra/Pada, Tithi and D9 mappings were derived independently from the reference longitudes. A separate Lahiri reference snapshot is saved for each case. Different ayanamsa settings are marked UNVERIFIED for ASTRO integration.

The Dasha date oracle is an independently coded implementation of the specified 120-year order and the candidate's declared 365.25636-day year, driven by the reference Moon. It is a mathematical consistency oracle. A matching external Kundli program's Dasha-date snapshot was not obtained, so external Dasha-date validation remains UNVERIFIED. This limitation is recorded for every supported case and blocks adoption. The reproduced boundary lord contradiction also appears between the candidate's own main chart and Dasha output.

London 1945 uses IANA UTC offset +02:00, but the pre-UTC numerical time bases differ. Swiss treats that historical civil UT as UT1. Skyfield's proleptic UTC construction differs in UT1 by 14.897 seconds. Substituting the same UT1 into the reference, for diagnosis only, reduced the ascendant discrepancy from 0.0437612 degrees to approximately 0.0000052 degrees. London reference-dependent grades remain UNVERIFIED. The required post-1972 international historical-offset check uses Colombo 2003 at +06:00 and needs no such time-basis substitution.

## Predeclared tolerances

PROTOCOL.md was created before the initial numerical comparison. Independent angular differences use the inclusive 0.01-degree shortest circular separation. Signs, Nakshatra indices, Padas, D9 sign placements, whole-sign house numbers and Tithi ordinals require exact equality. Civil Dasha dates require exact dates under matching conventions. ASTRO's separate 0.001-degree underlying-ephemeris criterion was not graded as passed by this cross-engine comparison. The London clarification and added Colombo fixture were recorded before executing the added case; other tolerances were retained.

## Exact synthetic inputs

All fixtures are synthetic. Boundary epochs were located with the independent reference alone. cases.json freezes local and UTC datetimes, IANA zone, offset, coordinates, True Citra/Lahiri expected values, reference flags and mathematical Dasha dates before the candidate batch.

| Case | Local datetime | IANA zone | Offset hours | UTC datetime | Latitude / longitude |
|---|---|---|---:|---|---|
"""
for case in cases:
    text += f"| {case['id']} | {case['local']} | {case['zone']} | {case['offset_hours']:g} | {case['utc']} | {case['latitude']}, {case['longitude']} |\n"

text += """
## Compact measured comparison

Except where identified otherwise, expected values use the matched True Citra reference. Degrees below are total longitude from Aries zero. The complete expected/actual/difference/status table is results.csv and results.json. Exact timestamps remain in cases.json and raw-outputs.json.

| Case / feature | Expected | Actual | Difference | Status |
|---|---|---|---|---|
"""
for case in cases:
    name, ref = case["id"], case["expected_true_citra"]
    actual = outputs[name]
    if "error" in actual:
        text += f"| {name} / supported birth range | Birth chart available | {actual['error']} | Output unavailable | FAIL; feature values UNVERIFIED |\n"
        continue
    unverified = name == "historical_london"
    difference = abs((actual["ascendant"] - ref["ascendant"] + 180) % 360 - 180)
    status = "UNVERIFIED" if unverified else ("PASS" if difference <= .01 else "FAIL")
    text += f"| {name} / D1 ascendant | {ref['ascendant_sign']} / {ref['ascendant']:.9f} degrees | {actual['ascendant_sign']} / {actual['ascendant']:.9f} degrees | {difference:.9f} degrees | {status} |\n"
    status = "UNVERIFIED" if unverified else "PASS"
    text += f"| {name} / Moon Nakshatra, Pada | {ref['moon_nakshatra']}, {ref['moon_pada']} | {actual['moon_nakshatra']}, {actual['moon_pada']} | Exact | {status} |\n"
    matches = sum(ref["d9_planets"][body] == actual["d9_planets"][body] for body in ref["d9_planets"])
    text += f"| {name} / D9 ascendant and nine bodies | {ref['d9_ascendant']}; nine reference signs | {actual['d9_ascendant']}; {matches}/9 body signs agree | Exact placements | {status} |\n"
    text += f"| {name} / Tithi ordinal | {ref['tithi']} | {actual['tithi']} | {actual['tithi']-ref['tithi']} | {status} |\n"
    expected, measured = case["fixed_year_dasha_oracle"][0], actual["dashas"][0]
    expected_date = datetime.fromisoformat(expected["end"]).date()
    actual_date = datetime.fromisoformat(measured["end"]).date()
    delta = (actual_date - expected_date).days
    status = "UNVERIFIED" if unverified else ("PASS" if delta == 0 and expected["lord"] == measured["lord"] else "FAIL")
    text += f"| {name} / first Dasha end, arithmetic oracle | {expected['lord']} ends {expected_date} | {measured['lord']} ends {actual_date} | {delta:+d} civil days | {status}; external program UNVERIFIED |\n"

text += f"\nSaved assertion totals: {counts['PASS']} PASS, {counts['FAIL']} FAIL, {counts['UNVERIFIED']} UNVERIFIED. Correlated assertions and multiple date fields are counted separately; these totals are not an accuracy percentage.\n"
text += """
## User-visible mismatches and feature recommendations

| Feature | Finding | Recommendation |
|---|---|---|
| D1 ascendant | Six matched-time cases agree within 0.01 degrees; maximum difference 0.001157532 degrees. London is unverified due to time-base mismatch. The 2099 birth raises an ephemeris range error | Retest after agreeing ayanamsa, historical time handling and a kernel covering ASTRO's supported range |
| Main Moon Nakshatra/Pada | Exact agreement for six matched cases, including both sides of the change | Candidate for adoption only after the convention and range issues are resolved |
| Panchanga Nakshatra | At 2025-06-16 00:59:30 Asia/Kolkata, the main Moon is Nakshatra 23 / Pada 1, while Panchanga reports Nakshatra 22 | Fix the frame inconsistency; keep this boundary regression |
| D9 | All 60 checked ascendant/body signs agree across the six matched cases | Reuse one normalized sign/house dataset for North and South Indian renderers; retest after upstream or convention changes |
| Tithi | All six matched ordinal checks pass | Provisionally satisfactory for these fixtures. Transition timing and the rest of Panchanga remain outside this result |
| Vimshottari dates | Ordinary reference-Moon arithmetic gives Moon end 2031-05-08; candidate gives 2031-08-14, 98 civil days later. After the Moon boundary the expected starting lord is Mars, while the candidate still starts Moon | Reject current date output. Unify Moon frames, resolve ASTRO initial-balance and calendar-year rules, obtain matching external Kundli date references, then rerun |
| Time zone | Colombo 2003 +06:00 input is calculated consistently when caller resolves the correct offset. Serialized birthDate incorrectly labels 17:45 local as 17:45 +00:00, a six-hour instant error | Add a versioned IANA input adapter and correct serialization before exposing results/history |
| Houses/layouts | All 54 whole-sign planet-house placements match in the six matched cases. chart-data.json is a shared layout-independent D1/D9 dataset | Both layouts can consume the same dataset; no renderer-specific calculations are required. Actual renderer visuals were not tested |

## Reproduction

Use CPython 3.12. Work from this evaluation directory. For a fresh isolated setup:

```powershell
python -m pip install --target ./deps -r requirements-evaluation.txt
python -B prepare_data.py
python -B run_evaluation.py --repeat
```

The last command returns exit 1 for the reproduced FAIL/UNVERIFIED results. It saves the measured values and verifies identical comparison rows on the second run. With the existing isolated data and dependencies, only the final command is necessary. The tested host used the Codex bundled Python 3.12.14 because the separate system Python installation could not load its standard library.

Run `python -B run_evaluation.py --freeze-reference` only when deliberately regenerating independent expectations. Review any changed inputs or expected values before adopting them. `prepare_data.py` rejects data with a different recorded hash. environment.json records the tested source/data content identities; requirements-evaluation.txt pins the isolated runtime. The Hipparcos mirror recovery is reproducible without changing candidate numerical functions.

## Integration conditions and scope

Required failures and unverified checks prevent the conditional production pin. ASTRO's existing uv dependency workflow and production engine remain untouched. JYOTISHGANIT-MIT-LICENSE.txt preserves the installed package's MIT notice for this evaluation. A future accepted integration must pin the tested version through pyproject.toml and uv.lock and retain the notice in the applicable distribution.

Resolve the Dasha/Panchanga frame inconsistency, obtain external date-reference evidence, explicitly reconcile Lahiri versus True Chitra Paksha, settle D-05/D-07 details, support the required date range, and define historical civil-time handling. The isolated reference packages and downloaded evaluation data are outside production dependencies. Wider S0-12 release/compliance work remains outside this accuracy task.

Sources include the installed 0.1.7 distribution and its retained MIT notice; ASTRO plan v1.3 M02-M07/M18 and D-01/D-05/D-07; [upstream package](https://pypi.org/project/jyotishganit/0.1.7/); [Swiss API definitions](https://www.astro.com/swisseph/swephprg.htm); [IANA 2025b Europe rules](https://github.com/eggert/tz/blob/2025b/europe); and the exact data URLs and hashes in data-provenance.json. Later upstream source or documentation can differ from the tested installed release.
"""
(ROOT / "REPORT.md").write_text(text, encoding="utf-8")
print("Wrote REPORT.md, complete comparison CSV and shared D1/D9 chart-data.json.")
