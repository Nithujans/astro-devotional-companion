# JyotishGanit accuracy evaluation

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
| ordinary | 2025-06-15T10:30:00 | Asia/Kolkata | 5.5 | 2025-06-15T05:00:00+00:00 | 28.6139, 77.209 |
| ascendant_before | 2025-06-15T12:18:35 | Asia/Kolkata | 5.5 | 2025-06-15T06:48:35+00:00 | 28.6139, 77.209 |
| ascendant_after | 2025-06-15T12:20:35 | Asia/Kolkata | 5.5 | 2025-06-15T06:50:35+00:00 | 28.6139, 77.209 |
| moon_before | 2025-06-16T00:57:30 | Asia/Kolkata | 5.5 | 2025-06-15T19:27:30+00:00 | 28.6139, 77.209 |
| moon_after | 2025-06-16T00:59:30 | Asia/Kolkata | 5.5 | 2025-06-15T19:29:30+00:00 | 28.6139, 77.209 |
| historical_london | 1945-07-01T12:00:00 | Europe/London | 2 | 1945-07-01T10:00:00+00:00 | 51.5074, -0.1278 |
| historical_colombo | 2003-07-12T17:45:00 | Asia/Colombo | 6 | 2003-07-12T11:45:00+00:00 | 6.9271, 79.8612 |
| required_range_2099 | 2099-06-15T10:30:00 | Asia/Kolkata | 5.5 | 2099-06-15T05:00:00+00:00 | 28.6139, 77.209 |

## Compact measured comparison

Except where identified otherwise, expected values use the matched True Citra reference. Degrees below are total longitude from Aries zero. The complete expected/actual/difference/status table is results.csv and results.json. Exact timestamps remain in cases.json and raw-outputs.json.

| Case / feature | Expected | Actual | Difference | Status |
|---|---|---|---|---|
| ordinary / D1 ascendant | Leo / 125.985110613 degrees | Leo / 125.984405128 degrees | 0.000705485 degrees | PASS |
| ordinary / Moon Nakshatra, Pada | 22, 2 | 22, 2 | Exact | PASS |
| ordinary / D9 ascendant and nine bodies | Taurus; nine reference signs | Taurus; 9/9 body signs agree | Exact placements | PASS |
| ordinary / Tithi ordinal | 19 | 19 | 0 | PASS |
| ordinary / first Dasha end, arithmetic oracle | Moon ends 2031-05-08 | Moon ends 2031-08-14 | +98 civil days | FAIL; external program UNVERIFIED |
| ascendant_before / D1 ascendant | Leo / 149.779089094 degrees | Leo / 149.778371077 degrees | 0.000718016 degrees | PASS |
| ascendant_before / Moon Nakshatra, Pada | 22, 2 | 22, 2 | Exact | PASS |
| ascendant_before / D9 ascendant and nine bodies | Sagittarius; nine reference signs | Sagittarius; 9/9 body signs agree | Exact placements | PASS |
| ascendant_before / Tithi ordinal | 19 | 19 | 0 | PASS |
| ascendant_before / first Dasha end, arithmetic oracle | Moon ends 2030-08-13 | Moon ends 2030-11-19 | +98 civil days | FAIL; external program UNVERIFIED |
| ascendant_after / D1 ascendant | Virgo / 150.220655996 degrees | Virgo / 150.219937918 degrees | 0.000718077 degrees | PASS |
| ascendant_after / Moon Nakshatra, Pada | 22, 2 | 22, 2 | Exact | PASS |
| ascendant_after / D9 ascendant and nine bodies | Capricorn; nine reference signs | Capricorn; 9/9 body signs agree | Exact placements | PASS |
| ascendant_after / Tithi ordinal | 19 | 19 | 0 | PASS |
| ascendant_after / first Dasha end, arithmetic oracle | Moon ends 2030-08-08 | Moon ends 2030-11-14 | +98 civil days | FAIL; external program UNVERIFIED |
| moon_before / D1 ascendant | Pisces / 340.673219790 degrees | Pisces / 340.672062258 degrees | 0.001157532 degrees | PASS |
| moon_before / Moon Nakshatra, Pada | 22, 4 | 22, 4 | Exact | PASS |
| moon_before / D9 ascendant and nine bodies | Libra; nine reference signs | Libra; 9/9 body signs agree | Exact placements | PASS |
| moon_before / Tithi ordinal | 20 | 20 | 0 | PASS |
| moon_before / first Dasha end, arithmetic oracle | Moon ends 2025-06-18 | Moon ends 2025-09-24 | +98 civil days | FAIL; external program UNVERIFIED |
| moon_after / D1 ascendant | Pisces / 341.387276822 degrees | Pisces / 341.386120078 degrees | 0.001156744 degrees | PASS |
| moon_after / Moon Nakshatra, Pada | 23, 1 | 23, 1 | Exact | PASS |
| moon_after / D9 ascendant and nine bodies | Libra; nine reference signs | Libra; 9/9 body signs agree | Exact placements | PASS |
| moon_after / Tithi ordinal | 20 | 20 | 0 | PASS |
| moon_after / first Dasha end, arithmetic oracle | Mars ends 2032-06-14 | Moon ends 2025-09-19 | -2460 civil days | FAIL; external program UNVERIFIED |
| historical_london / D1 ascendant | Leo / 142.102457356 degrees | Leo / 142.146218516 degrees | 0.043761160 degrees | UNVERIFIED |
| historical_london / Moon Nakshatra, Pada | 25, 3 | 25, 3 | Exact | UNVERIFIED |
| historical_london / D9 ascendant and nine bodies | Libra; nine reference signs | Libra; 9/9 body signs agree | Exact placements | UNVERIFIED |
| historical_london / Tithi ordinal | 22 | 22 | 0 | UNVERIFIED |
| historical_london / first Dasha end, arithmetic oracle | Jupiter ends 1951-05-21 | Jupiter ends 1950-06-18 | -337 civil days | UNVERIFIED; external program UNVERIFIED |
| historical_colombo / D1 ascendant | Sagittarius / 248.916339646 degrees | Sagittarius / 248.916282711 degrees | 0.000056934 degrees | PASS |
| historical_colombo / Moon Nakshatra, Pada | 19, 3 | 19, 3 | Exact | PASS |
| historical_colombo / D9 ascendant and nine bodies | Gemini; nine reference signs | Gemini; 9/9 body signs agree | Exact placements | PASS |
| historical_colombo / Tithi ordinal | 14 | 14 | 0 | PASS |
| historical_colombo / first Dasha end, arithmetic oracle | Ketu ends 2006-03-29 | Ketu ends 2006-04-07 | +9 civil days | FAIL; external program UNVERIFIED |
| required_range_2099 / supported birth range | Birth chart available | EphemerisRangeError('ephemeris segment only covers dates 1899-07-29 through 2053-10-09') | Output unavailable | FAIL; feature values UNVERIFIED |

Saved assertion totals: 284 PASS, 146 FAIL, 80 UNVERIFIED. Correlated assertions and multiple date fields are counted separately; these totals are not an accuracy percentage.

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
