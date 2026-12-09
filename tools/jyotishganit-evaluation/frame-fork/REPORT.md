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
