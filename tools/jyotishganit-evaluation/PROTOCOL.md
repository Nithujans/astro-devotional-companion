# JyotishGanit evaluation protocol

Declared before numerical comparison, 9 December 2026.

- Candidate JyotishGanit 0.1.7, isolated from ASTRO production dependencies.
- ASTRO requirements are Lahiri (D-01), calendar-year full Dasha stepping (D-07), 1900-2100, international births with IANA historical offsets, and common chart data for both layouts.
- Whole-sign houses are provisional for this evaluation because D-05 remains open.
- Candidate True Chitra Paksha will be compared with independently implemented Swiss Ephemeris True Citra. Such results do not establish Lahiri compliance.
- Independent numerical longitude tolerance 0.01 degrees shortest circular separation, declared inclusive. The separate 0.001 degree underlying-engine requirement remains an additional acceptance item.
- Signs, D9 signs, nakshatra index, pada and tithi ordinal require exact equality. Names may be normalized without changing indices.
- D1 ascendant is tested as both total longitude and sign-relative degree. D9 includes ascendant and Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu and Ketu.
- Dasha civil end dates require exact date agreement under the same declared calendar convention. An unavailable or unmatched initial balance/year convention is UNVERIFIED, even if duration arithmetic agrees. ASTRO full calendar-year increments will be checked separately.
- Cases are synthetic. Ordinary India; independent-reference-located ascendant sign boundary pair; independent-reference-located Moon nakshatra boundary pair; historical London summer time, 1945-07-01 12:00 Europe/London, expected UTC offset +02:00. Boundary search uses the reference engine only and fixtures are frozen before candidate execution.
- Preserve local/UTC inputs, offsets, coordinates, package/data hashes, reference settings, full raw results and category-level residuals. Run a second identical comparison for determinism.
- Any required failure or unverified output prevents production dependency pinning or engine replacement.

## Historical-time clarification before the additional case

The 1945 London probe exposed a reference-setting mismatch. Swiss UTC conversion treats this pre-UTC civil instant as UT1; Skyfield's proleptic UTC construction differs in UT1 by 14.897 seconds. All reference-dependent London numerical/categorical grades are UNVERIFIED, with original residuals retained. A same-UT1 diagnostic reduces the ascendant difference to about 0.0000052 degrees, identifying the time-base cause. The required international historical-offset acceptance case is additionally tested at synthetic 2003-07-12 17:45 Asia/Colombo, latitude 6.9271, longitude 79.8612. Its frozen IANA offset is +06:00, so UTC is 11:45. Tolerances and all other fixtures remain unchanged. This clarification does not promote London results to passing.
