# Sprint 0 requirements traceability

Current baseline: plan v1.3 and [SRS v1.1](../Devotional_Companion_App_Detailed_SRS.md). Trace M01–M35 and their FR/BR/AC IDs through SRS QA-02. Existing Sprint 0 evidence is scoped to the listed checks. [Open decisions and GAP-01 through GAP-20](../sprints/sprint-00/BLOCKERS.md#prioritized-readiness-checklist) track dependencies for the single launch.

| Task | Governing source | Evidence |
|---|---|---|
| S0-01 | §§3–6, M30/M31, Appendix L | Repository guides, diagrams, module map, risks and ADR-0001 |
| S0-02 | §3.3, M31 | Both dependency locks and four-service local Compose setup validated. |
| S0-03 | §3.3, M26/M31 | Increment 4 verified OpenAPI 3.1 and rendered operations; migration baseline now available. |
| S0-04 | D-19, M32 | Next.js build, English/Tamil shell, readiness fallback, manifest, icons and narrow-screen keyboard navigation verified. |
| S0-05 | §3.3, M31 | Disposable PostgreSQL upgrade → downgrade → upgrade verified by reading the revision table. |
| S0-06 | FR-03.15, M03/M05/M06, D-02/D-07 | Integer domain, exact Dasha durations, calendar stepping and provider contract; no production provider selected. |
| S0-07 | M30, Appendix D | Golden harness passes known inputs. TC-REF-01 and 19 additional independently sourced profiles remain outstanding. |
| S0-08 | R1/R2/R5/R7, M09–M12 | Blank source and versioned human-review templates accompany the intake workflow. Staffing and rights evidence tracked under S0-12. |
| S0-09 | M25/M26/M30 | Backend, web unit and browser tests, lint, formatting, types, dependency and secret scans executed locally. |
| S0-10 | M26/M30/M31 | CI workflow validated locally with actionlint and equivalent commands. Hosted GitHub run pending publication. |
| S0-11 | R8, M25/M26/M31 | Threats, data classification, access, redaction, dependencies, recovery and privacy checklist documented. Production/counsel sign-offs pending. |
| S0-12 | §§4/6, Appendix L | Decision tracking is current. Licence, trusted references, reviewer appointments and applicable sign-offs require external evidence. |

S0-03 Increment 3 exercises FR-26.13 response headers and supports FR-26.7 through restrictive browser access defaults. M30/M31 evidence is in the sprint test log. FR-26.1 HTTPS/HSTS still requires deployment-specific verification.

S0-12 Increment 2 maps D-19, M03 AC-03.1–3 and Appendices D.5/D.6 and L to the [deployment rights assessment](../decisions/DECISION_REGISTER.md#s0-12-increment-2-deployment-rights-assessment). Assessment complete; provider rights and independent accuracy evidence remain open.

S0-12 Increment 4 links D-19, M03 and Appendix L to the [component and delivery inventory](../decisions/DECISION_REGISTER.md#s0-12-increment-4-component-and-delivery-inventory). It records licensing dependencies for three planned deliveries. Independent M03 accuracy evidence remains open.

S0-07 (M30, Appendix D.1/D.2/D.5/D.6) now checks public manifest structure, reference consistency and the partial fixture checksum. S0-12 Increment 5 maps D-19 and M03 to the [client/server evidence](../decisions/DECISION_REGISTER.md#s0-12-increment-5-hosted-mobile-delivery-evidence). Both independent validation and rights review remain open.

S0-12 public proposal and targeted retry, 5 December 2026, maps M03, Appendix D.5 and Appendix L to the [epoch, integrity, coverage, time-validity and approval record](../decisions/DECISION_REGISTER.md#public-epoch-proposal-and-targeted-retry--5-december-2026). Publisher-text evidence supports the proposed non-personal epoch; local artifacts, runtime compatibility, exact reference request and counsel/owner approval remain outstanding. No astronomical acceptance result is recorded.

9 December 2026. M02-M07, M18, D-01/D-02/D-05/D-07 and Appendix D.5 map to the [JyotishGanit isolated evaluation](../../tools/jyotishganit-evaluation/REPORT.md). Synthetic fixtures cover ordinary input, ascendant and Nakshatra boundaries, historical international offsets and required range. Matching-convention passes, reproduced failures and unverified references are recorded individually; no production-engine acceptance is claimed.
