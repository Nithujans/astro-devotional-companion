# Independent reference collection · Appendix D

TC-REF-01 is blocked on source confirmation of the date, instant, location, timezone, ayanamsha and node convention. The inferred date cannot be used as an input. Nineteen further profiles are outstanding. Cover Tamil Nadu, Karnataka, Andhra Pradesh, Kerala, North India and Sri Lanka, including unknown time, a star boundary and pre-1950 timezone history.

For each private source record capture case ID, source/edition or software/version, permitted use, reviewer, UTC conversion and precision, convention versions, expected positions and provenance. Keep identifying inputs under restricted access. Track verification status and discrepancies separately. Compare provider to engine within 0.001°, independent software initially within 0.01° with convention differences explained; later Panchang transitions within one minute. Compare both node modes at the confirmed instant before D-02 sign-off. Independent accuracy remains unverified.

Run `node scripts/check-golden-manifest.mjs` from the repository root and `node --test scripts/check-golden-manifest.test.mjs` for synthetic negative cases. The current checker covers the two recorded case schemas. It reads only the public manifest and Dasha fixture. The sha256 field pins the UTF-8 fixture text with CRLF converted to LF. This first hash was computed from the existing fixture; it is a change-detection baseline. The blank profile template and private intake materials are outside the reference count.

## Reviewer handoff — 7 December 2026

| Accountable role | Immediate action | Evidence for handoff |
|---|---|---|
| Project owner | Appoint the astronomy reviewer and tradition advisor. Identify who can supply independently produced profiles. | Record a non-sensitive appointment reference and the assigned case IDs. Appointments remain pending. |
| Reference contributor | For TC-REF-01, seek the original configuration record. For the other 19, start with any independently documented D.6 case. | Keep source inputs, expected outputs, permission and identifying details in restricted storage. Use only a case ID, evidence reference and status in the board. |
| Astronomy reviewer | Check the recorded local date/time and precision, historical offset basis, UTC instant, place and coordinates, source software/version, calculation settings, ayanamsha and mean/true node choice. | Mark each field VERIFIED, UNCONFIRMED, CONFLICTING or BLOCKED. For an unknown-time case, explicitly identify which outputs the available precision supports. |
| Tradition advisor | Review convention applicability, D-02 node choice and B04 initial Dasha balance and rounding. | Record the convention, decision reference, scope and unresolved differences. |
| Engineering | Check completeness and manifest integrity. Queue supported numerical comparisons only after the comparison prerequisites are satisfied. | Keep fixture integrity and independent accuracy as separate results. |

TC-REF-01 has output evidence only. The original configuration is unavailable, and its inputs cannot be reconstructed from the displayed positions. The next intake milestone is one reviewer-assigned D.6 case with a permitted source, documented settings and independently produced expected outputs. The remaining 19 are outstanding until actual evidence arrives.
