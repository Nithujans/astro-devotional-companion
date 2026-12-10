# JyotishGanit 0.1.7 isolated frame correction

10 December 2026. Evaluation only. The overlay changes Panchanga and Vimshottari to use the same apparent geocentric, true ecliptic/equinox-of-date longitude helper used in the chart. Previously these paths used Skyfield's default J2000 ecliptic longitude. The sidereal subtraction, date arithmetic, thresholds, and DE421 kernel are unchanged. The upstream MIT notice is retained in LICENSE.

## Replay

From the prepared offline evaluation directory run `python -B frame-fork/replay.py` with CPython 3.12 and the saved deps and data directories. This builds a temporary fork from the hash-checked originals, applies the two overlay files, checks the import location, runs the saved comparison twice and tests 15 fields across three regression cases. No reference regeneration is involved. Byte identity of cases.json (SHA-256 1dd4d7225d027cc74784e190c211064a4e2a4f57b64eb804bcf86ab70d47dd21) was checked before and after. Exit 1 reflects remaining comparison failures/unverified rows. Each run returned 397 PASS, 33 FAIL and 80 UNVERIFIED (baseline 284/146/80). These are correlated assertions. See results.json for expected/actual values and differences.

| Case | Main Moon and Panchanga Nakshatra | Starting lord | First civil end (fixed-year oracle) |
| --- | --- | --- | --- |
| Ordinary | 22 | Moon | 2031-05-08 (baseline 2031-08-14) |
| Immediately before boundary | 22 | Moon | 2025-06-18 |
| Immediately after boundary | 23 | Mars | 2032-06-14 (baseline Moon, 2025-09-19) |

## Outstanding evidence

18 calendar-year anniversary checks fail. Ten calendar-year checks moved from PASS to FAIL when the starting dates changed; the fixed-year algorithm remains the same. Eight additional start/end fields differ by one civil day against the independent fixed-year arithmetic oracle (see ascendant_before, moon_before and moon_after). Seven serialized birth instants fail and the 2099 chart still exceeds DE421 coverage. The 80 unverified assertions include pre-UTC time-base differences, unavailable out-of-range results, the Lahiri convention and external Kundli date evidence. A matching civil day here establishes agreement with the saved arithmetic oracle only. Production adoption remains open.

## moon_before Rahu to Jupiter transition · 10 December 2026

Run `python -B frame-fork/trace_moon_before.py` in the prepared isolated evaluation. The trace observed the normal chart entry point at the Dasha longitude calculation and checked the saved fixed-year oracle without regenerating it.

| Quantity (local civil times, Asia/Kolkata) | Saved oracle | Fork |
| --- | --- | --- |
| Sidereal Moon longitude in degrees | 293.3241340149387 | 293.3238264740316 |
| Elapsed fraction of birth Nakshatra | 0.9993100511204019 | 0.9992869855523684 |
| Moon period start | 2015-06-18 23:54:50.058925 | 2015-06-19 01:56:09.125369 |
| Rahu end / Jupiter start | 2050-06-18 23:15:22.698925 | 2050-06-19 01:16:41.765369 |

The first measured difference entering Dasha arithmetic is the sidereal longitude (fork minus reference: −1.1071472655658 arcseconds). Its smaller elapsed fraction puts the Moon start 2:01:19.066444 later. That same offset persists at the Moon, Mars and Rahu ends. It crosses local midnight at the 2050 transition. Substituting the fork longitude into the independent oracle reproduced the traced fork timestamps to within one microsecond. This isolates the date effect without attributing the angular difference to a specific astronomical model component. The fixed-year control and fixture hash check passed (exit 0). Calendar-year convention checks remain open.

## moon_before apparent longitude components · 10 December 2026

At the saved UTC instant 2025-06-15 19:27:30, the reference apparent geocentric tropical Moon (Moshier) is 317.52414318005617° and the fork (DE421/Skyfield) gives 317.52383963224946°. The separately queried apparent True Citra correction is 24.200009165117454° in the reference and the fork’s apparent Spica correction is 24.20001315821787°. The reference queries used saved UT1 JD 2460842.3107665353. Both paths subtract the correction.

With fork minus reference as the sign convention, the tropical contribution is −1.092772104153″ and the correction contributes −0.014375161503″. The observed sidereal difference is −1.107147265566″. The closure residual is +8.95e−11″, consistent with floating-point arithmetic. This split identifies where the difference enters; attribution within the tropical calculation remains untested.

Reproduction: run `python -B frame-fork/compare_moon_components.py` in the prepared isolated evaluation. Exit 0. The fixture hash and saved fork sidereal result were checked. Calendar-year convention checks remain open.

## moon_before geometric and apparent tropical longitude · 10 December 2026

For 2025-06-15 19:27:30 UTC, both engines received the frozen TT JD 2460842.31156463. We used Earth-centred, ICRS-axis Cartesian vectors and projected every vector through the same Skyfield true ecliptic/equinox-of-date rotation. Signs below are fork minus reference.

| Stage | Moshier longitude (°) | DE421/Skyfield longitude (°) | Gap (″) |
| --- | ---: | ---: | ---: |
| Geometric | 317.52433782246044 | 317.5240341187433 | −1.093333382 |
| Light-time applied | 317.52075988047216 | 317.5204552464253 | −1.096682569 |
| Apparent | 317.5241430636342 | 317.5238396357543 | −1.092340368 |

The geometric-to-apparent shifts were −0.701131774″ (reference) and −0.700138760″ (fork). Differential light-time contributed −0.003349187″; the remaining apparent corrections together contributed +0.004342201″. Their net +0.000993014″ offsets a small part of the geometric difference.

**Reconciliation.** Returning to the original Skyfield UTC construction moves the fork by −0.000012617″ (−23.14 μs from the shared scalar TT). Switching from the common rotation/ICRS output path to the reference engine’s native tropical output at TT moves the reference by +0.000419119″. Its original UT call reproduced its native TT longitude at the reported precision. Thus −1.092340368″ − 0.000012617″ − 0.000419119″ = −1.092772104″.

**Limits.** The engines retain different lunar models, DE421 and Moshier. A common instant and projection isolate the geometric difference but do not identify which model is more accurate. The apparent stage uses each engine’s own correction implementation. The aberration and deflection contributions were measured jointly. The native-frame difference includes the reference engine’s orientation and output conventions; this comparison does not isolate a particular rotation term.

**Reproduction.** In the prepared offline environment run `python -B frame-fork/trace_tropical.py`. Exit 0. The script checks the returned Swiss flags, reproduces the earlier tropical gap and verifies the frozen fixture SHA-256 before and after. For the geometric, astrometric and apparent stages respectively, Swiss requested/returned flags were 137268/138868, 138788/138852 and 137252/137316. Calendar-year checks remain open. [Swiss flag definitions](https://www.astro.com/swisseph/swephprg.htm) · [Skyfield position definitions](https://rhodesmill.org/skyfield/positions.html)

## Conditional server-side calculation plan · 10 December 2026

Use JyotishGanit 0.1.7 with the evaluated frame correction as a candidate for the M03 chart position layer. Swiss Ephemeris/Moshier is an offline evaluation reference only. The proposed production server uses the approved non-Swiss runtime and data once verified. No Swiss package, data, build step or fallback belongs in ASTRO’s production backend, images or clients.

**Direct evidence.** From the prepared evaluation run `python -B frame-fork/compare_direct.py`. Exit 0 on 10 December. The fork’s normal chart output was compared with freshly queried Swiss True Citra longitudes at the same saved UT1 inputs. The queried values matched the frozen reference. With inclusive 0.01° independent comparison tolerance, six comparable cases each passed all nine checks (54/54). Maximum absolute discrepancies in degrees: ascendant 0.001157532, Sun 0.000003343, Moon 0.000346343, Mars 0.000078599, Mercury 0.000005860, Jupiter 0.000076413, Venus 0.000004944, Saturn 0.000037424, mean ascending node 0.000159508. The historical London case remains ungraded because the time bases differ. The 2099 chart is blocked by DE421 coverage. The frozen fixture digest passed before and after.

**Engineering sequence (proposed).**

1. Retain the frame-corrected fork as a candidate. First verify the required Lahiri implementation with matched Swiss Lahiri settings, keeping the current True Citra results as a control. Apply the independent tolerance and also test the separate 0.001° underlying-ephemeris criterion against the actual underlying ephemeris.
2. Resolve historical time handling, serialization, node policy and approved data for the required 1900–2100 span. Exercise the endpoints of that span, international offsets and boundary cases. Expand the reference set to Appendix D acceptance coverage; retain all failed/ungraded cases.
3. After technical and provider/data gates pass, pin the reviewed fork revision, runtime and kernel in a server-side adapter. Verify production dependency and image inventories exclude Swiss components. Web and mobile receive API results only.
4. Treat D9, Nakshatra/Pada, Panchanga and Dasha as separate acceptance items. This comparison grades only directly returned astronomical longitudes. It does not grade Ketu derived from Rahu, classifications derived from longitude, civil Dasha dates, or calendar-year conventions. For those features require independently sourced expected outputs under matching conventions before adoption.

## M03 Lahiri capability inspection (D-01)

**Unsupported in the inspected JyotishGanit 0.1.7 fork.** The installed distribution's METADATA (lines 109 and 327) documents True Chitra Paksha anchored to Spica. The birth-chart entry point accepts birth time, coordinates, offset, location name and name. It has no ayanamsa selector (`jyotishganit/main.py:23`). In `core/astronomical.py:127`, the sole correction takes apparent Spica longitude in the true ecliptic of date and subtracts 180°. At line 910 the chart calls that function unconditionally and labels the result True Chitra Paksha.

Panchanga and Vimshottari receive that chart value. Divisional charts inherit D1 positions. The strengths path independently calls the same fixed correction (`components/strengths.py:857`). The evaluation overlay changes only Panchanga and Vimshottari frame handling. Supplying a number to a lower-level function does not establish a chart-wide Lahiri implementation.

**Comparison disposition:** six-case Lahiri run blocked before numerical testing. The saved Swiss Lahiri expectations cannot supply the candidate side. The 54/54 True Citra results retain their original scope. The frozen cases.json SHA-256 is `1dd4d7225d027cc74784e190c211064a4e2a4f57b64eb804bcf86ab70d47dd21` in both the prepared evaluation and repository.

**Prerequisite for retest:** identify an independently implementable, documented Lahiri definition (reference epoch/value, precession and mean/true frame convention). A candidate needs a selectable correction, consistent use across chart consumers including strengths, and accurate model identification in output. Preserve True Citra as a control. Once supported, compare the six matched cases to the frozen offline Swiss Lahiri reference at the existing inclusive 0.01° limit.

## D-01 proposed independent Lahiri specification

**Evaluation profile, 10 December 2026.** Target the revised Indian Astronomical Ephemeris (IAE) Lahiri convention used from 1985. The Positional Astronomy Centre’s Rashtriya Panchang explanation gives the original reference of 23°15′00″ at 0h on 21 March 1956. The IAE 1989 p. 556 footnote, transcribed in the comparison provider’s documentation, reports a revision of +0.658″. The original page was not inspected directly. Treat the revision’s true-equinox interpretation and the IAU 1976/1980 reconstruction as the proposed numerical realization to verify against printed IAE values. The IMD publication record supports the publisher and use of terrestrial time. [PAC Panchang explanation](https://packolkata.imd.gov.in/panchang/en/explanation) · [IMD ephemeris description](https://mausam.imd.gov.in/responsive/indianAstronomicalEphemeris.php) · [1989 edition](https://books.google.com/books/about/The_Indian_Astronomical_Ephemeris.html?id=wkpGAAAAYAAJ) · [Historical citation and table reconstruction, Appendix E](https://www.astro.com/swisseph/swisseph.htm)

**Numerical contract.** Let t0 be 1956-03-21 00:00 terrestrial dynamical time (modern TT convention), JD 2435553.5. Set Atrue(t0) = 23°15′00.658″. Compute the IAU 1980 nutation in longitude Δψ at that TT, with its astronomical sign. Set Amean(t0) = Atrue(t0) − Δψ(t0). Advance the mean correction by Lieske’s IAU 1976 accumulated general precession in longitude, p_A, from t0 to t, evaluated for the initial epoch t0 and elapsed Julian centuries of 36525 TT days. Add the precession for forward dates; evaluate the signed interval for earlier dates. Use the full arbitrary-epoch expression for p_A (ecliptic of date), with arcsecond terms converted consistently. At t0 its increment must be zero. A constant annual rate or a moving Spica observation does not define this profile. [Lieske et al., 1977](https://ntrs.nasa.gov/citations/19770056356) · [Original paper and precession quantities](https://pantheon.ufrj.br/server/api/core/bitstreams/9c1a8100-b137-48c5-b35b-25720ff490fc/content)

**Frame contract.** Atrue(t) = Amean(t) + Δψ1980(t). Subtract Amean from a mean-equinox tropical longitude, or Atrue from a true-equinox tropical longitude in the matching realization; normalize to [0°, 360°) after subtraction. Nutation changes the longitude origin, distinct from apparent-place light-time and aberration. Skyfield’s native true ecliptic of date uses a different precession/nutation realization. For Lahiri, express directions and the ascendant in the specified historical frame, or explicitly transform the fiducial into the chart frame before subtraction and verify the transformation. Record the frame, TT, model and value. A default Swiss Lahiri result can differ slightly through model choices; log that difference without calibrating the candidate to it.

**Fork wiring.** Add an explicit chart-scoped choice at calculate_birth_chart. Keep the existing True Chitra path and return label as the control. Pass the same choice through calculate_all_positions, the ascendant, node conversion and planetary strengths (which currently recalculates its own correction). Compute the correction once per evaluation instant in the selected frame. D1 positions feed sign, Nakshatra/Pada, houses and divisional charts. Panchanga’s absolute sidereal limbs and Vimshottari’s birth Moon must use that same frame and correction. Tithi and Karana use the Sun–Moon difference, where a common origin offset cancels. Transition searches evaluate at each trial instant. Preserve the independent node and civil-year conventions. Swiss stays in the offline comparator only.

**Acceptance before integration.** Verify the revised true anchor, mean-to-true round trip, and at least one separately sourced off-epoch IAE row with its printed precision and frame identified. Include dates on both sides of the anchor and wraparound. Then run the six comparable frozen Swiss Lahiri cases at ≤0.01° and replay the True Citra control with its existing expectations. Record direct angular results separately from derived chart and period outputs. The 0.658″ revision is smaller than the 36″ library-comparison tolerance, so the anchor needs its own precision check. No Lahiri implementation or accuracy approval is recorded here.

## D-01 published-value test definitions (10 December 2026)

**Historical anchor — provisional.** IAE 1989, printed p. 556 footnote, is cited for 23°15′00.658″ at 1956-03-21 00:00 ephemeris time (TT convention, JD 2435553.5). The reported precision is 0.001″. The true-equinox interpretation comes from the secondary reconstruction. The 1989 volume record was accessible, but the page itself was unavailable. The PAC index lists 2024–27; its 1989 ZIP path returned 404 and an Internet Archive title/year search returned no item. Exact primary wording, precision and frame therefore await inspection. [1989 catalogue](https://books.google.com/books/about/The_Indian_Astronomical_Ephemeris.html?id=wkpGAAAAYAAJ) · [Footnote transcription and interpretation](https://www.astro.com/swisseph/swisseph.htm)

**Dated row — verified from the publisher PDF.** IAE 2024, printed p. 417 (PDF page 424), first column, January 1: **24°11′27.1″ true**, precision 0.1″. The heading gives 05:29; the Indian Calendar time convention on p. 374 is IST (UT + 5h30m), also printed explicitly with 05:29 on adjacent p. 418. Use 2024-01-01 05:29 IST, equivalent to 2023-12-31 23:59 UTC. Preserve this civil label through conversion to TT. The footer distinguishes the true quantity from the mean by adding longitude nutation. Page 376 says that the precession polynomial used in the edition dates from 2021 and gives its J2000 mean origin. Consequently this is a modern-edition test of precession **and** nutation. A discrepancy alone cannot invalidate the historical IAU 1976 realization. [PAC official ZIP](https://packolkata.imd.gov.in/download/IAE2024.zip). Extracted PDF SHA-256: `3b1a0e9610db95811f5ea9ea0326fb77283b8119fa8f936ff775ab462702e73b`.

| Independent test contract | Acceptance and status |
| --- | --- |
| Revised historical true anchor | Once the 1989 page and frame are confirmed, compare the unrounded true result with 23°15′00.658″ at the anchor. Require agreement when rounded to 0.001″. The original 23°15′00.000″ must fail. Blocked on primary evidence. |
| Off-epoch true table value | For the 2024 publication model, require the true result to round to 24°11′27.1″ at the stated civil instant (nearest 0.1″). Reject a mean-only result. For the historical model, report the signed residual as a cross-edition diagnostic until a model-matched historical row is obtained. |

Use decimal round-to-nearest (ties to even as an explicit test convention), normalize circular differences, and record the unrounded residual. These are specifications for future tests. Neither was executed against a Lahiri implementation; neither expected value comes from a candidate or a Swiss runtime call. Historical implementation acceptance still needs a legible p. 556 and a dated row under the historical model.

### Historical source retrieval

The Indian Institute of Astrophysics catalogues the 1989 volume (record 9366). The offline comparator’s historical discussion locates the dated table on printed p. 512 and the revised-anchor footnote on p. 556. Neither page was available for direct inspection. The local ephemeris PDF found was the 2024 edition. [IIA holding](https://library.iiap.res.in/cgi-bin/koha/opac-detail.pl?biblionumber=9366) · [Table locator, Appendix E](https://www.astro.com/swisseph/swisseph3.pdf#page=57)

Obtain both complete printed pages with headings and footnotes, and the time-convention explanation if referenced. Use the first unambiguously dated 1989 row other than the flagged 10 May entry. Transcribe the value, time standard, frame and precision before running the candidate. Compare the unrounded candidate at the same instant and frame after decimal rounding to the row’s printed unit (ties to even by test convention). A printed tenths-of-an-arcsecond row would require agreement at 0.1″; actual precision and expected value remain unset. Both historical checks remain blocked.

### Second modern benchmark from IAE 2025

The corrected IAE 2025, printed p. 374 (PDF p. 380), and IAE 2024, printed p. 376, give the same J2000.0 mean origin of 23°51′25.53″, the same T = (JD − 2451545)/36525 and the same five signed polynomial coefficients. Both cite Capitaine et al. (2003). The 2025 table footer on printed p. 415 (PDF p. 421) confirms the same true convention as the 2024 footer: add nutation in longitude to the mean ayanamsa. The printed relation alone does not specify a unique nutation series.

**Frozen book expectation for the modern profile:** 1 May 2025, 05:29 IST (30 April 2025, 23:59 UTC), true ayanamsa **24°12′39.7″**. The date and digits were read from printed p. 415, second date column, first row; the same row also appears at the bottom of the first date column. The heading gives 05:29, and the calendar explanation on printed p. 372 identifies IST and its +05:30 offset. This date is beyond the last row in the 2024 comparison table. Compare the unrounded true result at that instant after decimal rounding to the nearest 0.1″, ties to even as ASTRO’s test convention. Record the signed residual. Use alongside the verified 1 January 2024 row. These are independent published expectations for candidate testing; no candidate calculation was run. The historical 1989 checks remain open.

**Provenance:** the supplied ZIP matched a fresh HTTPS retrieval from the [publisher](https://packolkata.imd.gov.in/download/IAE2025.zip), SHA-256 `b63b94e2138e8efca945bf0eaf2d8d06ef6cc619b2f092d360a51da49d6c6733`. Extracted `IAE_PDF_2025_Corrected.pdf` SHA-256: `584ea1e4bbfc89ea206ffb026602dc0fedb4c4f37a8f45e5a5f1cc7c5e618bb0`. These are locally calculated hashes.

### Modern nutation model and strength of the table evidence

Both editions identify the same rigorous reduction: the full IAU 2000A nutation series with the adjustments for IAU 2006 precession. For longitude the printed expression is equivalent to Δψ = Δψ₂₀₀₀ₐ × [1 + (0.4697 − 2.7774 T) × 10⁻⁶]. The multiplier is dimensionless. T = (JD_TT − 2451545.0)/36525 in Julian centuries. Convert the table’s IST instant to TT before evaluation. The accompanying obliquity term Δε is a separate quantity; only longitude nutation Δψ enters the scalar ayanamsa sum. Visually checked in [IAE 2024](https://packolkata.imd.gov.in/download/IAE2024.zip), printed p. 440 (PDF p. 447), and [IAE 2025](https://packolkata.imd.gov.in/download/IAE2025.zip), printed p. 438 (PDF p. 444), under “Reduction for nutation - rigorous formulae”.

The explanation explicitly connects this series to the daily 0h TT nutation tables (pp. 18–32). The ayanamsa tables (2024 p. 417; 2025 p. 415) explicitly add nutation in longitude to mean ayanamsa. Neither those footers nor the ayanamsa polynomial explanations (2024 p. 376; 2025 p. 374) name the nutation series or cross-reference the rigorous reduction. Using adjusted 2000A for the modern ayanamsa is therefore a source-supported implementation hypothesis. The daily nutation table epoch is distinct from the 05:29 IST benchmark instant.

Retain both independent true-value checks: 2024-01-01 05:29 IST → 24°11′27.1″ and 2025-05-01 05:29 IST → 24°12′39.7″. Compare after rounding to 0.1″ with the existing ties-to-even convention and record unrounded residuals. Agreement at this precision cannot identify a unique series. This review inspected published definitions only; numerical candidate results and historical D-01 verification remain open.

### Modern IAE two-row numerical replay

Run `python -B frame-fork/evaluate_modern_iae.py` from the prepared evaluation directory. The offline run used Skyfield 1.53 built-in time data, the printed fifth-degree mean polynomial, and full IAU 2000A longitude nutation with the printed IAU 2006 adjustment. Both 05:29 IST inputs correspond to 23:59 UTC on the previous date; TT − UTC is 69.184 s. All angle columns below use arcseconds. Residual is computed true minus printed true, before rounding.

| TT instant | Mean | Adjusted Δψ | True | Signed residual | Nearest 0.1″ / frozen |
| --- | ---: | ---: | ---: | ---: | --- |
| 2024-01-01 00:00:09.184 | 87092.435927059 | −5.359093675 | 87087.076833383 | −0.023166617 | 87087.1 / 87087.1 PASS |
| 2025-05-01 00:00:09.184 | 87159.356117627 | +0.306460595 | 87159.662578222 | −0.037421778 | 87159.7 / 87159.7 PASS |

Exit 0, 2/2 passed with decimal round-half-even. The expected numbers are transcribed from the previously frozen table entries. The calculation uses no Swiss calls, coefficients or outputs. This confirms agreement at the printed precision for these instants. The model attribution remains indirect and the historical IAE 1989 source gate remains open.

### Modern IAE chart integration

The isolated overlay now accepts `calculate_birth_chart(..., ayanamsa_mode="modern_iae")` and reports “Modern IAE (2021 onward)”. The default and explicit `true_citra` retain the Spica-based correction. The chart computes the chosen value once and supplies it to the ascendant, planets including nodes, Panchanga, Vimshottari and motional strengths. Divisional charts use the resulting D1 data. Unsupported mode names raise ValueError. The standalone strength helper retains its prior default for existing callers.

Run `python -B frame-fork/verify_chart_modes.py` from the prepared evaluation. Exit 0. Both full chart results reproduced the frozen printed values with decimal round-half-even at 0.1″: 2024-01-01 residual −0.023166617″ and 2025-05-01 residual −0.037421778″ (computed minus printed). The check verified the shifts in D1 planet longitudes and the shared correction passed to Panchanga, Vimshottari and motional strengths, and rejected an unsupported historical mode. Default True Citra reproduced all 510 saved comparison rows exactly (397 PASS, 33 FAIL, 80 UNVERIFIED). The run used the offline evaluation data, checked the frozen fixture digest and did not load the Swiss module. These benchmarks verify the correction at two instants; derived chart and date outputs still need independent acceptance evidence. Historical Lahiri verification remains open.

### Independent D1 Moon longitude at the 2025 Asvini exit

The [corrected IAE 2025](https://packolkata.imd.gov.in/download/IAE2025.zip), printed p. 373 (PDF p. 379), defines the end of the first Nakshatra as the geocentric Moon reaching exactly 13°20′ along the nirayana ecliptic. Printed p. 386 (PDF p. 392), Gregorian May 25 row, lists that exit at 11h12.4m IST. This supplies a known angular boundary and a rounded event time; it is not a continuously tabulated longitude with subarcsecond precision. The geographic inputs use the volume’s central station; the Moon observable is geocentric. The event epoch is 2025-05-25 11:12:24 IST = 05:42:24 UTC = 05:43:33.184 TT.

In the prepared evaluation run `python -B frame-fork/compare_iae_moon.py`. The modern_iae chart returned 13.3324975020° (13°19′56.991007″) at the printed epoch. Signed shortest residual (chart minus boundary) = −3.008993″. **PASS** at the existing inclusive 0.01° independent angular limit. Separately, interpreting the table’s 0.1-minute precision as nearest rounding gives a ±3-second interval. Its endpoints had residuals −4.889849″ and −1.128137″. At +4 and +5 seconds they were −0.501184″ and +0.125768″. The chart crosses 4–5 seconds late: **FAIL** at printed-time precision, within the project’s 1-minute transition tolerance on this case. Nearest-time rounding is the diagnostic convention; the source pages establish the display precision. Exit 1 preserves the stricter discrepancy. Cause unassigned.

Control replay: `python -B frame-fork/verify_chart_modes.py` exited 0, both frozen ayanamsa rows passed, and all 510 True Citra comparison rows reproduced their previous dispositions. Neither run imported Swiss. Historical Lahiri and wider planetary accuracy remain open.

### Second preselected Moon exit (Bharani)

Selected the next dated exit on printed p. 386 of the same corrected IAE 2025 before running the chart. The 26 May row gives Nakshatra 2 ending at 08h23.7m IST (08:23:42 IST, 02:53:42 UTC); by p. 373 its geocentric nirayana Moon boundary is 26°40′. The source PDF hash matched the previously recorded digest. Signed residuals are chart minus boundary at the printed instant.

| Exit | Residual | Chart crossing relative to print | ≤36″ | Within ±3 s | Within ±60 s |
| --- | ---: | ---: | --- | --- | --- |
| Asvini, 25 May | −3.008993″ | +4 to +5 s | PASS | FAIL | PASS |
| Bharani, 26 May | −2.392740″ | +3 to +4 s | PASS | FAIL | PASS |

The Bharani residuals at +3 and +4 s are −0.500454″ and +0.130308″. The later crossing repeats, with a lag about one second smaller. The ±3 s test assumes rounding to nearest tenth-minute. Two consecutive rows do not establish a general bias. Running `python -B frame-fork/compare_iae_moon.py` in the prepared evaluation reproduced both rows, exit 1 for the strict printed-time checks. Swiss was not imported. Historical validation remains open.
