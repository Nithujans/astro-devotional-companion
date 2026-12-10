# ASTRO project status

Internal M05 demo, 8 December 2026. The web and Expo clients calculate the starting Mahadasha and its remaining duration from a supplied sidereal Moon longitude through FastAPI. The Sagittarius 13°40′ demo passed in Edge and the mobile component with the running API. The owner also confirmed the full English → Tamil → English round trip in Android Expo Go. Phase 1A remains gated. [Test evidence](sprints/sprint-00/TEST_RESULTS.md#supplied-longitude-dasha-demo)

**Current public-case checkpoint, 5 December 2026.** The four outstanding public-case artifacts were retrieved and coverage metadata verified. Six candidate wheels now match PyPI digests. The proposed public case remains unexecuted. [Manifest](decisions/ephemeris-candidates.json).

**4 December 2026.** The owner excluded Swiss Ephemeris from the product and directed server-side Skyfield/JPL work. Artifact versions, hashes, rights and the first public comparison remain pending. [Decision and comparison criteria](decisions/DECISION_REGISTER.md#s0-12-server-side-ephemeris-decision)


## Current status · 2 December 2026

One public launch covers M01–M35 and all specified capabilities on web/PWA, Android and iOS together. Internal milestones sequence implementation only. Web uses React/Next.js, mobile uses React Native + Expo + TypeScript, and the backend uses Python/FastAPI. Owner clarification, 2 December 2026. The complete public launch is scheduled for **14 January 2027**. Complete implementation and release acceptance before that date. Mobile calculations run on the ASTRO server. The ephemeris library and numerical data stay on ASTRO infrastructure; mobile users receive calculated results. Separate customers receive user access to the ASTRO service only. Sprint 0 remains in progress. The schedule has no verified completion forecast. Historical web/backend checks cover their recorded scope only. Mobile readiness, provider rights, independent accuracy, reviewer/content approvals and complete release evidence remain outstanding. B01 is closed for receipt of the corrected report. Use the [prioritized readiness checklist](sprints/sprint-00/BLOCKERS.md#prioritized-readiness-checklist) and [current decision register](decisions/DECISION_REGISTER.md).

## Historical progress through 1 December 2026

Release labels and missing-document observations below describe the earlier baseline.

30 November 2026 · Sprint 0 IN_PROGRESS · Phase 1A awaiting sprint completion and owner approval.

Batch A established the repository inventory, decisions, traceability, source intake and local service configuration. The engineering foundation still requires application startup, migration, calculations, fixtures and CI evidence.

## Starting inventory

Local main at 422627c matched origin/main. The working tree already contained the removal of the tracked plan from docs/ and its copy under docs/project/. The v1.2 baseline dated 29 November is the [existing plan](project/Devotional_Companion_App_Final_Project_Plan.md). The handoff alias PROJECT_PLAN.md and the secondary PROJECT_UNDERSTANDING.md were absent. The detailed SRS identifies itself as a stakeholder-review draft.

The checkout contained the README, AGENTS instructions, workflow PDF, SRS, plan, architecture blueprint, sprint prompt and desktop.ini. No application, dependency manifest, lockfile, test suite or CI workflow was present at inspection.

Follow the [task board](sprints/sprint-00/TASKS.md), [test evidence](sprints/sprint-00/TEST_RESULTS.md) and [blockers](sprints/sprint-00/BLOCKERS.md).

## Master prompt batch · 30 November 2026

Started from clean main at 20ba56b. The master prompt, board and traceability matrix now cover S0-01 through S0-12. S0-01 documentation is complete. S0-02 has a cross-platform Node setup command and verified PostgreSQL and Redis services. Next, implement S0-03 backend startup and dependency-aware readiness, then add the backend service and lock its dependencies. Frontend startup, migrations, CI and Phase 1A approval remain pending.

## S0-03 · Increment 1

The FastAPI backend now runs through Compose with locked Python dependencies. Liveness and readiness passed unit and real HTTP checks, including independent dependency failures and recovery. S0-03 remains IN_PROGRESS. Next implement shared validation and sanitized exception handling, followed by configurable CORS/security middleware and the S0-05 persistence and migration integration. [Evidence](sprints/sprint-00/TEST_RESULTS.md)

## Development workflow update

The root AGENTS.md now requires an evidence-based **Next Development Step** and a copy-ready prompt after every development task. S0-03 remains in progress. Increment 2 covers shared request validation and sanitized exception handling and is pending review before execution.

## S0-03 · Increment 2 completed

API v1 now attaches server-generated request IDs to HTTP responses, sanitizes validation and exception responses, and correlates structured diagnostics. All 32 backend tests passed. Compose verified healthy dependencies, both health routes, and real 404/405 responses. See the [API contract](api/ERROR_HANDLING.md) and [test evidence](sprints/sprint-00/TEST_RESULTS.md). S0-03 remains in progress; Increment 3 is pending review.

## 1 December 2026 · S0-03 Increment 3 completed

The backend now enforces an explicit browser origin allowlist and sets security headers on success, preflights and errors. All 61 backend tests passed. The local Compose service was tested with an explicit origin and restored to the empty default. S0-03 remains IN_PROGRESS pending foundation acceptance review and S0-05 integration. Phase 1A remains gated.

## Sprint 0 review · 1 December 2026

Local engineering foundation verified. The board records ten DONE tasks and two BLOCKED tasks (S0-07 independent references and S0-12 stakeholder evidence). Next.js, FastAPI, PostgreSQL and Redis run in Compose. The first Alembic revision tracks schema versions; it creates no product tables. Pure integer astrology and exact period-duration tests are independent of any production ephemeris. The source catalogue contains blank metadata forms.

See the [test evidence](sprints/sprint-00/TEST_RESULTS.md) and [completion report](sprints/sprint-00/COMPLETION_REPORT.md). Sprint 0 remains open. Phase 1A requires evidence review and explicit owner approval.

### S0-07 Increment 2 · 1 December 2026

The plan-transcribed TC-REF-01 values passed internal consistency checks. Independent verification is BLOCKED at intake: no private source reference or reviewer evidence accompanied this request. Zero of the 20 required profiles have independent verification recorded. Phase 1A remains gated.

S0-07 Increment 2 source review: the owner-identified chart preview corroborates the transcribed output values. The original inputs, provider conventions and human sign-off remain unconfirmed. TC-REF-01 remains blocked for independent validation; 19 more profiles are outstanding.
TC-REF-01 follow-up: only the previously reviewed output preview could be identified. Field-level intake statuses are recorded in the golden manifest. Independent comparison remains blocked.
Owner clarification: TC-REF-01 preview is for reference only. Independent verification remains blocked on separate input/settings evidence and provider and use approvals.
Owner confirms that the original configuration is currently unavailable. TC-REF-01 remains blocked until new evidence arrives. The next available Sprint 0 work is the S0-12 ephemeris licensing options review.

### S0-12 Increment 1 · 1 December 2026

Completed the [ephemeris options brief](decisions/DECISION_REGISTER.md#s0-12-increment-1--ephemeris-licensing-options--1-december-2026). It compares both Swiss licences with local JPL data via Skyfield and assigns the outstanding review questions. S0-12 remains blocked on stakeholder evidence. S0-07 and Phase 1A retain their existing gates. Next proposed increment is S0-12 Increment 2, owner and counsel review preparation.

S0-12 Increment 2 completed the [deployment rights assessment](decisions/DECISION_REGISTER.md#s0-12-increment-2-deployment-rights-assessment). Web/PWA first and local Compose are confirmed. Legal operator, ownership and customer access await owner evidence. Provider selection, procurement and independent astronomical verification remain OPEN. Phase 1A remains gated.

S0-12 Increment 3 is BLOCKED pending the dated owner declaration. The [intake record](decisions/DECISION_REGISTER.md#s0-12-increment-3-owner-declaration-intake) identifies the missing operator, signing authority, server/client title references and five deployment dispositions. Resume this increment when owner evidence arrives. Provider selection, procurement and TC-REF-01 validation remain OPEN.

The returned owner form contained no answers or evidence references. S0-12 Increment 3 remains BLOCKED on owner input.

Current S0-12 Increment 3 status: owner statements and five deployment choices are recorded in the [current owner response](decisions/DECISION_REGISTER.md#current-owner-response). Separate-customer deployments are intended. Owner-specified declaration date is 14 January 2027. Increment 3 intake is complete. Rights evidence and counsel review remain outstanding. Provider selection, procurement and independent verification remain OPEN.

S0-12 Increment 4 completed the [candidate delivery inventory](decisions/DECISION_REGISTER.md#s0-12-increment-4-component-and-delivery-inventory) for PWA, native and customer-operated installations. The owner declaration is the available ownership reference. B03 awaits packaging details, supporting rights evidence and counsel review. Provider selection, procurement and independent TC-REF-01 validation remain OPEN.

## Sprint 0 evidence checkpoint · 2 December 2026

The [hosted mobile delivery evidence](decisions/DECISION_REGISTER.md#s0-12-increment-5-hosted-mobile-delivery-evidence) records owner intent, observed dependencies and UNCONFIRMED release and authority evidence. The S0-07 integrity check passes for one partial public fixture and one blocked reference case. Independent confirmations remain zero of 20. B02/B03 remain open. See [executed checks](sprints/sprint-00/TEST_RESULTS.md).

### Mobile foundation · 3 December 2026

Audit complete; implementation verification BLOCKED. The architecture specifies React Native + Expo + TypeScript and server-side calculations. This checkout contains only backend and web applications. The host has Node and npm; mobile dependencies, scripts, Expo config and TypeScript setup are absent. Neither platform produced a JS export, native build or device result. [Verification evidence](sprints/sprint-00/TEST_RESULTS.md#mobile-foundation-verification). Phase 1A remains gated.

### S0-04 mobile foundation · Increment 2 complete

The [mobile shell](../apps/mobile/index.tsx) supersedes the earlier missing-project finding. Expo SDK 58 resolves for both platforms, and separate development JavaScript exports passed. Native compilation, device testing and release readiness remain open. [Sprint evidence](sprints/sprint-00/TEST_RESULTS.md#mobile-foundation-increment-2).

S0-12 provenance checkpoint, 4 December 2026. Candidate dependency graph and bundled time-data evidence recorded. Outstanding external artifact checks and counsel/owner decisions gate the public comparison. [Evidence and responsibilities](decisions/DECISION_REGISTER.md#candidate-provenance-checkpoint).

5 December 2026 · S0-12 remains PARTIAL. Five candidate wheel checksums match PyPI. NumPy, DE440s and two external time files remain UNCONFIRMED. Epoch validation is BLOCKED. [Retry evidence](decisions/ephemeris-candidates.json).

5 December 2026 · S0-12 public proposal and targeted retry PARTIAL. Proposed 2025-01-01T00:00:00Z, Moon 301 from Earth geocentre 399. Publisher digests, target-pair coverage and epoch-specific time-table text checked. Curl and Node retries failed on DNS; four local artifacts and actual SPK metadata remain unverified. Counsel and owner approval responsibilities recorded; B03 remains OPEN. Calculations unrun, dependencies uninstalled, changes uncommitted. [Review record](decisions/DECISION_REGISTER.md#public-epoch-proposal-and-targeted-retry--5-december-2026).

5 December 2026 · S0-07 synthetic M03 comparison harness completed. All 23 focused cases and 88 backend tests passed. S0-07 independent profiles, S0-12 rights and provider approval, TC-REF-01 validation and Phase 1A remain gated. [Verification](sprints/sprint-00/TEST_RESULTS.md#m03-synthetic-comparison-verification).

5 December 2026, S0-12 provenance recheck. Fresh official downloads reproduced all four pinned byte counts and local SHA-256 values. NumPy matched the recorded PyPI SHA-256 and DE440s matched the recorded NAIF MD5. Publisher checksums for the time tables remain unconfirmed. The kernel segments and both time tables cover the proposed epoch. B03 remains OPEN for runtime compatibility, astronomy review, counsel disposition and dated owner route approval. [Verification](sprints/sprint-00/TEST_RESULTS.md#s0-12-four-artifact-provenance-recheck).

5 December 2026. S0-12 public-case configuration desk review complete. B03 remains OPEN. Astronomy lead to sign off time conversion, fixed-frame geometry and diagnostic tolerance; runtime evidence, counsel and owner dispositions remain pending. [Review and acceptance evidence](decisions/DECISION_REGISTER.md#s0-12-public-case-configuration-review).

5 December 2026, S0-12. B03 open. All four astronomy-lead dispositions await a dated evidence reference. Runtime, licensing and owner approval remain open. [Disposition intake](decisions/DECISION_REGISTER.md#s0-12-astronomy-lead-disposition-intake).

5 December 2026. S0-12. Dated AI dispositions recorded: time REVISE, frame and tolerance ACCEPT, remote solution UNRESOLVED. B03 remains open for accountable adoption, runtime evidence, counsel and owner route approval. [Reviewer evidence](decisions/DECISION_REGISTER.md#s0-12-dated-ai-technical-review).

5 December 2026. S0-04 mobile follow-up Increment 3 completed. The Android/iOS home screen switches between English and Tamil using the existing web titles. The selected language lasts for the current session. Next proposed Increment 4 is device accessibility verification of this screen with large text and a screen reader.

S0-04 mobile Increment 4, 5 December 2026. PARTIALLY COMPLETED. English/Tamil controls have explicit accessible names. Android Expo Go development server and component checks passed on the host. Physical Android interaction, large text, focus and TalkBack: USER VERIFICATION REQUIRED. iOS device and VoiceOver: UNVERIFIED. Phase 1A remains gated.

5 December 2026. S0-04 mobile Increment 4 remains PARTIALLY COMPLETED. Android owner recording confirms Expo Go displayed ASTRO and switched English to Tamil and back. Both buttons remained visible at the recorded font setting. Maximum-font reachability, TalkBack and keyboard focus remain unverified; iOS VoiceOver remains unverified.

5 December 2026. S0-04 mobile Increment 4 remains PARTIALLY COMPLETED. Android component and bundle recheck passed; outstanding device observations are listed in the [test record](sprints/sprint-00/TEST_RESULTS.md#s0-04-android-accessibility-recheck). Phase 1A remains gated.

5 December 2026, S0-04 mobile Increment 4. PARTIALLY COMPLETED. Android launch, bilingual headings, large-text reachability and layout, and TalkBack control and selection announcements passed on the owner's phone. Logical focus order remains unverified; hardware keyboard results and maximum-font confirmation are outstanding. iOS VoiceOver remains unverified. [Device evidence](sprints/sprint-00/TEST_RESULTS.md#s0-04-android-device-results-reported-by-owner).

5 December 2026. S0-04 mobile Increment 4 remains PARTIALLY COMPLETED. Android selection verified for both languages. Expo Go provides a Tools button; Image attribution, reverse traversal and post-switch focus await device observation. Prior Android passes stand. iOS VoiceOver unverified. [TalkBack evidence](sprints/sprint-00/TEST_RESULTS.md#s0-04-android-talkback-selection-and-overlay).

S0-04 Increment 4. Tools-disabled TalkBack observation recorded; swipe navigation remains unverified. [Device evidence](sprints/sprint-00/TEST_RESULTS.md#s0-04-android-talkback-selection-and-overlay).

S0-04 Increment 4. Android tester reached Tamil and selected English by TalkBack swipe with Tools disabled. Exact traversal order and focus after activation remain open. [Device evidence](sprints/sprint-00/TEST_RESULTS.md#s0-04-android-talkback-selection-and-overlay).

S0-04 Increment 4, Android TalkBack (Tools disabled). User-verified PASS: immediately after selecting Tamil, focus stayed on the Tamil button. Exact reverse traversal order remains unverified. Earlier passes stand; iOS VoiceOver remains unverified.

S0-04 mobile Increment 4. Android reverse traversal passed for both tested left swipes from selected Tamil through English to the Tamil heading. Post-switch focus retention was previously verified. Exact maximum-font setting and hardware keyboard testing remain unconfirmed; iOS VoiceOver remains unverified.

5 December 2026. S0-09 mobile language-switch regression completed. From apps/mobile, npm.cmd test passed (1 test, 0 failures) and npm.cmd run typecheck passed. The owner reports Android font/display and physical-keyboard passes. Prior TalkBack observations stand. iOS VoiceOver remains UNVERIFIED.

S0-10 mobile CI integration completed locally. The independent Node 24 mobile job uses apps/mobile/package-lock.json and runs npm ci, npm test and npm run typecheck. Hosted GitHub Actions remains UNVERIFIED. Phase 1A remains gated.

5 December 2026. S0-09 mobile audit triage completed. Three moderate package entries trace to two minimatch advisories through Expo fingerprinting. Remediation remains open with engineering pending a compatible upstream release or separately validated override. [Audit evidence](sprints/sprint-00/TEST_RESULTS.md#s0-09-mobile-dependency-audit-triage).

6 December 2026. S0-09 isolated compatibility check completed. Fingerprint-scoped minimatch 11.0.10 preserved tested behavior and audited clean. Adoption is pending; the project lockfile still resolves 10.2.6.

6 December 2026. S0-09 mobile audit remediation completed locally. Scoped override adopted, zero audit findings, unchanged fingerprint and both development exports passing. Track upstream support for removal. [Verification and removal criteria](sprints/sprint-00/TEST_RESULTS.md#s0-09-mobile-override-adoption).

6 December 2026. S0-10 hosted mobile CI VERIFIED for push commit 327312ea998acccdcd2458e3e0120492edfa6c01 containing the scoped override and regenerated lockfile. [Foundation run 21](https://github.com/Nithujans/astro-devotional-companion/actions/runs/47608943704), [mobile job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/47608943704/job/145953919254): SUCCESS. Step 4 npm ci, step 5 npm test and step 6 npm run typecheck each completed successfully.
Sprint 0 S0-12: Tamizharasu supplied a scoped written view on client-only 0.0.1 dated 6 December 2026. See the [counsel disposition](compliance/CLIENT_ONLY.md#counsel-disposition). Browser inclusion remains unverified and commercial release remains blocked.
7 December 2026 — S0-07 reviewer handoff prepared in [reference intake](../data/golden-tests/REFERENCE_INTAKE.md). Next evidence is an appointment and one independent D.6 profile. Phase 1A remains gated.
8 December 2026 — S0-07: BPHS Venus/Venus duration and Patel D9 sign table passed. Coverage is limited to duration and deterministic sign mapping. Independent profile and reviewer gates remain open.
8 December 2026 — S0-07: BPHS Mrigasira time-based example reviewed. Printed balance reproduced from the ghati/pala pairs despite two inconsistent intermediates. A longitude-based reference is still needed to test ASTRO birth_balance. See [source review](sprints/sprint-00/TEST_RESULTS.md#s0-07--bphs-mrigasira-birth-balance-8-december-2026).
8 December 2026 — S0-07: BPHS longitude-based Ketu birth-balance example passed through birth_balance(). This verifies the balance from a supplied longitude; independent profile and reviewer gates remain open.
8 December 2026 — S0-07: BPHS Sagittarius 13°20′ row verified (Venus, 20 years). Adjacent Ketu result verified separately as an ASTRO integer-boundary regression. Existing gates unchanged.
8 December 2026 — S0-07: Santhanam BPHS vol. 2, ch. 46, PDF p. 21, Dhanu 13°40′: printed Venus balance 19y 6m 0d. ASTRO returned exactly 39/2 years (234 months), with no rounding. Independent accuracy and reviewer gates remain open.
8 December 2026 — S0-07: BPHS Vol. 2, Ch. 46, PDF p. 22, Sagittarius 27°00′: Sun balance 5y 10m 6d. ASTRO matched exactly; existing gates remain open.
8 December 2026 — S0-07: Sagittarius 30°00′ and Capricorn 0°00′ in BPHS Vol. 2, Ch. 46 agree: Sun, 4 years 6 months 0 days. The shared 270° sidereal longitude passed through birth_balance() with exactly 54 months remaining.
8 December 2026 — S0-07: BPHS Pisces 30°00′ closes Mercury at 0y 0m 0d; Aries 0°00′ opens Ketu at 7y 0m 0d. ASTRO normalizes both 360° and 0° to the opening Ketu period. Existing gates remain open.
8 December 2026 — S0-07 birth-balance coverage assessed. One independent lord-order and duration table across the three cycles is recommended. First civil end date and Moon-position validation remain separate open items.
8 December 2026 — S0-07: all 27 sidereal Nakshatra starts matched the BPHS lord and full duration, including Ketu (7 years) at 0°, 120° and 240°. Arithmetic coverage for supplied longitudes only.
8 December 2026 — S0-07: reviewed first Dasha civil end date. D-07 whole-year stepping is documented; first-end derivation remains blocked on the GAP-04 arithmetic contract and an independent dated reference. No fixture added.

8 December 2026 · S0-04 physical Android Expo Go. Owner recording shows Virgo 12°40′ returning Moon — 8 years, retained as சந்திரன் — 8 ஆண்டுகள் after switching to Tamil. The Tamil calculator also displayed a result after editing the inputs again. In a subsequent physical Android check, the owner reported Sagittarius 13°40′ displayed “Venus — 19 years, 6 months” in English and “சுக்கிரன் — 19 ஆண்டுகள், 6 மாதங்கள்” in Tamil. Both results PASS. The owner confirmed that switching back to English without recalculating displayed “Venus — 19 years, 6 months”. Physical Android round-trip PASS. No video or frames added to Git.

9 December 2026 · S0-09 verified bilingual mobile handling of out-of-range minutes. The physical Android demo remains complete. iOS VoiceOver is open pending a separate test. [Sprint results](sprints/sprint-00/TEST_RESULTS.md)

9 December 2026 · S0-09 mobile calculator recovery passed simulated failure and retry with the same longitude. All four mobile component tests and TypeScript passed. [Sprint evidence](sprints/sprint-00/TEST_RESULTS.md)

9 December 2026 · S0-09 web calculator recovery passed the focused browser test and web TypeScript check. The S0-04 iOS VoiceOver check remains open. [Sprint results](sprints/sprint-00/TEST_RESULTS.md)

9 December 2026 · S0-10 verified shell navigation, live Dasha calculation and simulated recovery together locally (3/3). Hosted evidence for this suite remains pending. [Sprint results](sprints/sprint-00/TEST_RESULTS.md)

9 December 2026 · S0-10 hosted browser verification OPEN. [Foundation run 33](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48146229242) matched commit 52ebc510a945a81e1d519d168de269b8b29f2782. The [integration job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48146229242/job/147760832106) stopped at the web formatting check before Playwright.

9 December 2026 · S0-10 web formatting blocker fixed locally. Hosted Playwright verification awaits an authorized push of the fix.

9 December 2026 · S0-10 hosted browser verification COMPLETE. [Foundation run 35](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48244174937), commit f39bf153d636b2dced6fc81a3849696c992a5e9c. The [integration job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48244174937/job/148098436184) passed web formatting and all three Playwright tests in 8.3 seconds.

9 December 2026 · S0-10 backend formatting remediation passed locally. [Run 35 backend log](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48244174937/job/148098436280) flagged only tests/golden/test_book_calculations.py. Ruff 0.17.6 from uv.lock formatted that file. Hosted verification of the fix is pending; commercial release eligibility remains open.

9 December 2026 · S0-10 hosted backend Ruff fix VERIFIED. [Foundation run 37](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48253956641) for commit 711c126fb40aa4ba5758fbba434457a3aa7a06b0: [backend job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48253956641/job/148130944466) completed successfully. Ruff reported 20 files already formatted. Commercial release eligibility remains open.

9 December 2026 · S0-10 reconciled [foundation run 37](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48253956641). Backend, integration, mobile and secrets passed. Commercial release eligibility failed. Sprint 0 remains partially completed; see the [completion report](sprints/sprint-00/COMPLETION_REPORT.md).

9 December 2026 · S0-12 reconciled all 15 run #37 archive identities against collected texts, shipping evidence and scoped counsel review. Commercial release remains BLOCKED. [Evidence and roles](compliance/RELEASE_CHECKLIST.md#run-37-archive-reconciliation--9-december-2026)

9 December 2026 · S0-12 [web candidate trace](compliance/evidence/web-deps-e868059/REPORT.md). Three dev dependencies confirmed at build time. Standalone package files absent; bundled retention remains unverified in the server and browser. Commercial release remains blocked.

9 December 2026 · S0-12 [private webpack trace summary](compliance/evidence/web-deps-e868059/private-build-summary/REPORT.md): three exact lint-tool packages absent from the node and browser compiler graphs. All 23 compiler JS chunks matched the original candidate. Unmatched generated artifacts remain unverified. Commercial release remains blocked.

9 December 2026 · S0-12 recorded three [inventory dispositions](compliance/RELEASE_CHECKLIST.md) for candidate e868059. Verified exclusion covers 7 server and 16 browser webpack chunks. Copied or unmatched artifacts lacking provenance remain UNVERIFIED.

9 December 2026 · S0-12 [copied polyfill evidence](compliance/evidence/web-deps-e868059/POLYFILL.md). Runtime bytes match both exact upstream npm archive members. The three lint packages have no identified source import or declared runtime dependency path; embedded-code attribution remains UNVERIFIED. Release gate active.

9 December 2026 · S0-12 [polyfill reproduction](compliance/evidence/web-deps-e868059/POLYFILL.md). Both upstream-source builds matched the candidate chunk SHA-256. All three tooling packages are VERIFIED EXCLUDED as modules of this polyfill. Other unresolved artifact dispositions and the commercial release gate remain open.

9 December 2026 · S0-12 [launcher provenance](compliance/evidence/web-deps-e868059/LAUNCHER.md). The upstream Next.js 16.4.6 generator and candidate config reproduced all 7,878 bytes of server.js. Runtime dependency attribution remains separately scoped. Release gate active.

9 December 2026 · S0-12 [server manifest replay](compliance/evidence/web-deps-e868059/SERVER_MANIFESTS.md). Both candidate build outputs reproduced byte-for-byte. The runtime ships the middleware build manifest; the interception rewrite manifest is build-only at the traced path. Commercial release gate active.

9 December 2026 · S0-12 [browser manifest verification](compliance/evidence/web-deps-e868059/BROWSER_MANIFESTS.md). Shipped SSG bytes matched across build-ID directories; build manifest generator replay reproduced both distinct digests. Release gate active.

## Internal M05 Mahadasha sequence

9 December 2026

The internal M05 backend now exposes the current Mahadasha balance and eight subsequent full periods for a supplied sidereal Moon longitude. Existing balance clients retain their API. The focused API suite passed (5 tests) and the backend regression suite passed (128 tests). Sprint 0 remains open, Phase 1A remains gated and commercial release remains blocked. [Test evidence](sprints/sprint-00/TEST_RESULTS.md#internal-m05-mahadasha-sequence)

9 December 2026 · JyotishGanit 0.1.7 isolated accuracy evaluation completed. Eight synthetic cases were replayed twice. Required frame/Dasha-date, time serialization and supported-range problems prevent adoption; Lahiri and external Kundli date validation remain unverified. Production dependencies and calculation engine preserved. [Evaluation](../tools/jyotishganit-evaluation/REPORT.md).

10 December 2026 · Isolated JyotishGanit evaluation: the moon_before geometric Moon longitude gap is −1.093333″ on common axes at shared TT. Differential apparent corrections add +0.000993″. Calendar-year checks remain open. [Trace](../tools/jyotishganit-evaluation/frame-fork/REPORT.md#moon_before-geometric-and-apparent-tropical-longitude--10-december-2026).

10 December 2026 · M03 candidate planning: 54/54 direct JyotishGanit vs Swiss reference longitude checks passed across six matched True Citra cases. London and 2099 remain open. The conditional server-side plan keeps Swiss confined to isolated comparison and requires Lahiri, coverage and data approval before integration. [Evidence and plan](../tools/jyotishganit-evaluation/frame-fork/REPORT.md#conditional-server-side-calculation-plan--10-december-2026).

M03 / D-01 · JyotishGanit 0.1.7 fork inspection found a fixed True Chitra Paksha implementation and no chart-wide Lahiri mode. The six-case Lahiri comparison is blocked pending a candidate implementation. [Capability evidence](../tools/jyotishganit-evaluation/frame-fork/REPORT.md#m03-lahiri-capability-inspection-d-01).

D-01 · The [proposed independent Lahiri specification](../tools/jyotishganit-evaluation/frame-fork/REPORT.md#d-01-proposed-independent-lahiri-specification) records the revised IAE anchor, mean/true frame handling, fork consumers and acceptance checks. Original-page and off-epoch table corroboration remain open.

D-01 source follow-up: the official IAE 2024 table on p. 417 was visually verified; its precession model changed in 2021. The 1989 anchor page and a historical-model off-epoch row remain outstanding. [Acceptance tests and sources](../tools/jyotishganit-evaluation/frame-fork/REPORT.md#d-01-published-value-test-definitions-10-december-2026).

M03 / D-01 · IAE 2025 p. 415 supplies the second modern true-ayanamsa benchmark (1 May 2025). The 2024/2025 polynomial and mean-to-true convention agree. Historical-source verification remains open. [Evidence](../tools/jyotishganit-evaluation/frame-fork/REPORT.md#second-modern-benchmark-from-iae-2025).

M03 / D-01 · Both modern IAE editions specify IAU 2000A nutation with IAU 2006 adjustments and TT centuries. The ayanamsa footers identify the longitude term; their link to that particular series is inferred. [Source pages and unchanged benchmarks](../tools/jyotishganit-evaluation/frame-fork/REPORT.md#modern-nutation-model-and-strength-of-the-table-evidence).

M03 / D-01 · Offline modern IAE replay passed both frozen true-ayanamsa rows at 0.1″ precision using adjusted IAU 2000A. Residuals were −0.02317″ (2024) and −0.03742″ (2025). Historical D-01 remains open. [Results](../tools/jyotishganit-evaluation/frame-fork/REPORT.md#modern-iae-two-row-numerical-replay).

M03 / D-01 · The isolated JyotishGanit chart entry point supports modern IAE. Both published rows passed and the default True Citra replay matched all 510 saved rows. Historical Lahiri and production adoption remain open. [Verification](../tools/jyotishganit-evaluation/frame-fork/REPORT.md#modern-iae-chart-integration).

M03 / D-01 · The modern IAE D1 Moon passed the 0.01° angular criterion at the published Asvini exit (−3.008993″); its crossing was 4–5 seconds later than the printed epoch and failed the nearest-0.1-minute check. [Evidence and control replay](../tools/jyotishganit-evaluation/frame-fork/REPORT.md#independent-d1-moon-longitude-at-the-2025-asvini-exit).

M03 / D-01 · A preselected second IAE 2025 Moon exit (Bharani) crossed 3–4 s late versus 4–5 s for Asvini. Both meet project angular and timing limits; both miss the nearest-tenth-minute diagnostic. [Two-case replay](../tools/jyotishganit-evaluation/frame-fork/REPORT.md#second-preselected-moon-exit-bharani).
