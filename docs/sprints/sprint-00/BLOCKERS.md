# Sprint 0 blockers

**Current public-case checkpoint, 5 December 2026.** B03 update: byte retrieval resolved. External SHA-256 evidence remains unconfirmed for DE440s and both time files. Runtime compatibility, astronomy review, counsel and owner approval remain outstanding. B02, M03 accuracy and Phase 1A remain gated.

| Item | Dependency and evidence needed | Responsible role | Impact |
|---|---|---|---|
| B01 | RESOLVED 2 December 2026. Verified the [corrected report](../../project/ASTRO_Corrected_Project_Understanding_Report.md) against the v1.3 delivery baseline. | Project owner | Document availability closed; substantive SRS issues tracked below |
| B02 | Confirm TC-REF-01 time, place and conventions with source; collect 19 further trusted profiles. | Astronomy lead and tradition advisor | Independent validation, D-02 |
| B03 | Record licensed provider route or validate the alternative; confirm applicable conventions. | Engineering, owner and advisor | S0-06/07 and sprint sign-off |
| B04 | Pin initial balance rounding and confirm birth inputs before date-dependent TC-DASHA-01 assertions. | Astronomy lead and advisor | Exact golden dates |
| B05 | Verify reviewer qualifications, source permissions and assignments; record Appendix L approvals. | Content lead and owner | Content readiness and sprint review |
| B06 | RESOLVED. Local Docker engine started; PostgreSQL and Redis passed live checks. | Local development | Live SQL/Redis smoke checks |

## Prioritized readiness checklist

Read top to bottom for dependency priority. Rows can proceed in parallel where the last column permits. [SRS v1.1 §14](../../Devotional_Companion_App_Detailed_SRS.md) retains the underlying proposals and acceptance gates. B01 closed only the missing-document issue. Substantive differences such as stored-angle quantization and publication states still need decisions.

| Priority and item | Evidence or answer needed | Accountable role | Blocks | Independent work |
|---|---|---|---|---|
| P0 · B03, M03, D-19, GAP-18 | Confirm authority/title evidence and route-specific rights for hosted calculations and the distributed mobile client. Engineering documents server and client artifacts. Customers receive user access only. Obtain approved licensing route. | Owner for scope/procurement, counsel for rights, engineering for artifact inventory | Provider integration, hosted production use and purchasing | Provider-neutral contracts, synthetic tests |
| P0 · B02, D-02, GAP-13, M30 | Permitted original TC-REF-01 inputs/settings and reviewer, 19 further independent profiles, node decision and D.5 residuals | Astronomy lead and tradition advisor | Verified chart results and downstream accuracy claims | Golden-manifest integrity and exact-input checks |
| P0 · B05, R1/R2/R5, D-09/D-16/D-17, GAP-05/GAP-06/GAP-17 | Qualified reviewers, precise editions, rights, language schema, publication/withdrawal and offline policy (D-20); approved parihara gates | Content lead, language reviewers, tradition advisor and rights lead | Canonical schema freeze, publication, audio/offline distribution and restricted content | Empty schemas, synthetic workflow and access tests |
| P1 · B04, D-01/D-05/D-07, GAP-01/GAP-02/GAP-04/GAP-10/GAP-14/GAP-20 | Approve angle quantization, derived date range, initial/fractional balance and leap-day rules, thresholds, house system and per-varga/extended Dasha specs. Antardasha delivery is settled; arithmetic and entitlement evidence are due. | Astronomy lead, tradition advisor and product | Exact date assertions, chart and advanced calculations | Pure integer boundary and known duration tests |
| P1 · D-10/D-22, GAP-07/GAP-08/GAP-15 | Specify each required regional convention, location and sunrise standard; verify festival rules and occurrences, dashboard states and inputs | Tradition advisor, content lead and QA | Regional calendar, festival reminders and validated dashboard | Synthetic loading/empty/error states |
| P1 · D-11/D-12/D-13/D-14, GAP-03/GAP-11/GAP-12/GAP-18/GAP-20 | Approve consent, family limits/downgrade, grace/refunds/deletion, ad copy, billing/store contracts and entitlement transitions | Product, finance and privacy/legal | Account and commerce policies, native billing | Synthetic entitlement/state-machine cases |
| P1 · GAP-09/GAP-16, M08/M15 | Approve quiet hours, DST/zone policy, fallback language, dispatch metric and deterministic ranking/empty states | Product, notification engineering and content lead | Reminder dispatch and recommendation acceptance | Transport fakes and scheduling test vectors |
| P2 · D-15/D-18, GAP-19, M25/M31/M33, QA-03 | Residency, support access, retention, recovery/load targets, hosted CI, production restore/security evidence and platform-specific accessibility, signing and store evidence | Security, operations, QA and legal | Production operations and joint launch | Local checks and synthetic recovery rehearsals |

**Smallest independent task:** the [S0-07 manifest check](TASKS.md#proposed-independent-engineering-work--s0-07) can use existing repository fixtures. Passing it supplies integrity evidence only.

## Historical blocker updates through 1 December 2026

Earlier B01 and release references below describe those checkpoints.

S0-03 increment 1 verification completed using the container Python runtime. B01 (missing secondary report) remains open and does not block backend engineering. The test client emitted one upstream HTTPX deprecation warning; revisit the client dependency during S0-09.

Increment 2 closed the Starlette TestClient warning by replacing the dev-only HTTPX fallback with HTTPX2 2.17.0. The earlier unexplained backend start-timestamp change remains open for investigation. B01 remains open. Neither blocked the Increment 2 checks.

### Owner handoff · 1 December 2026

B02–B05 remain open. Supply privately held source references and a qualified reviewer for TC-REF-01; confirm collection status and ownership for the 19 other D.6 profiles. Record licence evidence, D-02 comparison and advisor decision, initial balance rounding and confirmation of applicable defaults (especially D-01/D-10/D-19). For a leap-day anniversary with no matching day the current domain raises ValueError pending a confirmed date policy.

The content lead needs named qualified independent reviewers, rights decisions and source records for the Appendix L worklist. The templates record zero approvals. B01 remains a secondary-document gap. The historical backend start-timestamp investigation remains open. Hosted CI and production restore/HTTPS checks have no execution evidence here.

S0-07 Increment 2 intake · 1 December: B02 awaits a private source pointer, source edition/software version, permitted-use evidence, reviewer evidence, confirmed date/instant and time zone/offset, place and calculation conventions. D.1 supplies transcribed expected outputs only. The remaining 19 profiles have no supplied or verified intake records. B03 remains open for approved provider/licensing evidence and the advisor decision on D-02. The inferred date is excluded from pass/fail inputs.

TC-REF-01 preview located. B02 now requires the private chart input/settings record, identifiable source provenance, permitted-use confirmation and qualified reviewer evidence. B03 still requires the approved ephemeris/licensing route and advisor decision. One supplied preview is already tracked in Git; owner disposition of the existing copy/history remains open. The private intake directory is ignored for future untracked files.
B02/B03 follow-up: the exact new reference did not resolve to a separate file. The matching output preview is unchanged. An accessible input/settings record, documented permitted use and approved provider route are still required; reviewer evidence remains outstanding.
B02 disposition: original configuration currently unavailable, as confirmed by owner. Reopen source verification only when new primary evidence is available. B03 licensing research can proceed independently; provider approval remains open.

B03 · S0-12 Increment 2. The [assessment](../../decisions/DECISION_REGISTER.md#s0-12-increment-2-deployment-rights-assessment) assigns the operator, title and deployment declaration to the project owner, component rights to counsel, procurement authority to the owner and technical validation design to engineering. B03 remains OPEN. B02 still requires independently supported reference inputs and review.

B03 · S0-12 Increment 3 BLOCKED. Project owner to supply the dated [declaration fields and scenario dispositions](../../decisions/DECISION_REGISTER.md#s0-12-increment-3-owner-declaration-intake). Engineering owns component and delivery evidence; counsel owns route-specific rights review. B02 remains open independently.

B03 follow-up: blank form received. The project owner still owes the dated answers and evidence references listed in the intake.

B03 update: owner identified as proposed operator, signer and claimed server/client rights holder. Owner to supply available ownership and authority evidence references for counsel. Declaration dated 14 January 2027 by the owner. Separate-customer deployments are intended. Counsel to assess title and authority; engineering to inventory components by delivery target. See the [current owner response](../../decisions/DECISION_REGISTER.md#current-owner-response). B02 remains open.

B03 · Increment 4. The [delivery inventory](../../decisions/DECISION_REGISTER.md#s0-12-increment-4-component-and-delivery-inventory) identifies missing owner title/authority references, native delivery mode and customer handoff terms. Engineering owns artifact evidence, counsel owns per-delivery rights review and the owner owns procurement. B03 and independent reference blocker B02 remain OPEN.

### Current B02 and B03 checkpoint · 2 December 2026

B02 remains OPEN pending confirmed TC-REF-01 inputs/settings, permissions, reviewer evidence and independent comparisons, plus 19 other profiles. The public fixture checksum establishes a baseline for change detection only. B03 remains OPEN pending the owner’s non-sensitive authority/title and publisher references, engineering’s release artifacts and counsel’s rights review. [Delivery assessment](../../decisions/DECISION_REGISTER.md#s0-12-increment-5-hosted-mobile-delivery-evidence).

B03 remains OPEN. Engineering must authenticate the missing wheel/data artifacts and test the candidate graph on the intended platform. Counsel reviews per-file rights and the owner approves the route before comparison. [Inventory](../../decisions/ephemeris-candidates.json). B02 and Phase 1A remain gated.

B03 · 5 December. NumPy, kernel and Earth-orientation retrieval timed out; leap-second retrieval stopped on TLS error. Exact epoch, applicable data and rights approval still block the public case. B02, M03 accuracy and dependent Phase 1A remain gated.

B03 · 5 December public-proposal follow-up. Epoch/target/centre are now proposed as 2025-01-01T00:00:00Z / Moon 301 / Earth geocentre 399. Astronomy review is pending. Official publisher text supports the interval and time-record checks, while both curl and Node retrieval failed on DNS for NumPy, DE440s and the two time files. Local integrity, actual SPK metadata and platform compatibility remain unverified. Counsel owes exact-artifact and hosted-output rights dispositions; the owner owes dated artifact-route approval. [Routing record](../../decisions/DECISION_REGISTER.md#public-epoch-proposal-and-targeted-retry--5-december-2026).

5 December 2026, S0-12 provenance recheck. Fresh official downloads reproduced all four pinned byte counts and local SHA-256 values. NumPy matched the recorded PyPI SHA-256 and DE440s matched the recorded NAIF MD5. Publisher checksums for the time tables remain unconfirmed. The kernel segments and both time tables cover the proposed epoch. B03 remains OPEN for runtime compatibility, astronomy review, counsel disposition and dated owner route approval. [Verification](TEST_RESULTS.md#s0-12-four-artifact-provenance-recheck).

5 December 2026. S0-12 public-case configuration desk review complete. B03 remains OPEN. Astronomy lead to sign off time conversion, fixed-frame geometry and diagnostic tolerance; runtime evidence, counsel and owner dispositions remain pending. [Review and acceptance evidence](../../decisions/DECISION_REGISTER.md#s0-12-public-case-configuration-review).

5 December 2026, S0-12. B03 open. All four astronomy-lead dispositions await a dated evidence reference. Runtime, licensing and owner approval remain open. [Disposition intake](../../decisions/DECISION_REGISTER.md#s0-12-astronomy-lead-disposition-intake).

5 December 2026. S0-12. Dated AI dispositions recorded: time REVISE, frame and tolerance ACCEPT, remote solution UNRESOLVED. B03 remains open for accountable adoption, runtime evidence, counsel and owner route approval. [Reviewer evidence](../../decisions/DECISION_REGISTER.md#s0-12-dated-ai-technical-review).

5 December 2026. Owner directed application development to proceed independently of astronomer verification. S0-12 sign-off is deferred. Public-case execution, provider/licensing approval, TC-REF-01 validation and Phase 1A approval remain open.

5 December 2026, S0-04 mobile Increment 4. Device tester to report largest-font layout, TalkBack speech/selection/focus and hardware keyboard result or availability. No new observation supplied. iOS VoiceOver requires a separate device or simulator check. [Test record](TEST_RESULTS.md#s0-04-android-accessibility-recheck).

5 December 2026, S0-04 mobile Increment 4. PARTIALLY COMPLETED. Android launch, bilingual headings, large-text reachability and layout, and TalkBack control and selection announcements passed on the owner's phone. Logical focus order remains unverified; hardware keyboard results and maximum-font confirmation are outstanding. iOS VoiceOver remains unverified. [Device evidence](TEST_RESULTS.md#s0-04-android-device-results-reported-by-owner).

5 December 2026. S0-04 mobile Increment 4 remains PARTIALLY COMPLETED. Android selection verified for both languages. Expo Go provides a Tools button; Image attribution, reverse traversal and post-switch focus await device observation. Prior Android passes stand. iOS VoiceOver unverified. [TalkBack evidence](TEST_RESULTS.md#s0-04-android-talkback-selection-and-overlay).

5 December 2026. S0-04/S0-09 evidence update: owner reports Android physical-keyboard and font/display passes. Exact settings and device versions remain undocumented. iOS VoiceOver still requires separate testing.

S0-10 mobile CI: local acceptance passed. Hosted run pending authorized publication of the workflow and S0-09 test files. npm ci reported three moderate vulnerabilities; engineering to triage the locked dependency tree under S0-09. Phase 1A remains gated.

5 December 2026. S0-09 mobile audit triage completed. Three moderate package entries trace to two minimatch advisories through Expo fingerprinting. Remediation remains open with engineering pending a compatible upstream release or separately validated override. [Audit evidence](TEST_RESULTS.md#s0-09-mobile-dependency-audit-triage).

6 December 2026. S0-09 isolated compatibility check completed. Fingerprint-scoped minimatch 11.0.10 preserved tested behavior and audited clean. Adoption is pending; the project lockfile still resolves 10.2.6.

6 December 2026. S0-09 mobile audit remediation completed locally. Scoped override adopted, zero audit findings, unchanged fingerprint and both development exports passing. Track upstream support for removal. [Verification and removal criteria](TEST_RESULTS.md#s0-09-mobile-override-adoption).

6 December 2026. S0-10 hosted mobile CI VERIFIED for push commit 327312ea998acccdcd2458e3e0120492edfa6c01 containing the scoped override and regenerated lockfile. [Foundation run 21](https://github.com/Nithujans/astro-devotional-companion/actions/runs/47608943704), [mobile job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/47608943704/job/145953919254): SUCCESS. Step 4 npm ci, step 5 npm test and step 6 npm run typecheck each completed successfully.

9 December 2026 · JyotishGanit integration remains BLOCKED on reproduced Dasha/Panchanga frame inconsistency, mismatch with D-07 calendar-year stepping, required 1900-2100 coverage, UTC metadata correctness and historical time-basis handling. D-01 Lahiri remains unmatched; external Dasha-date references and D-05 adoption remain unverified. The isolated assessment leaves production dependencies unchanged and preserves existing release gates. [Evidence](../../../tools/jyotishganit-evaluation/REPORT.md).
