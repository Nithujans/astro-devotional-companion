# Sprint 0 board

8 December 2026 · S0-04 internal client verification with the M05 calculator. Web and Android JavaScript implementation and automated demo complete. The owner verified Sagittarius 13°40′ on physical Android across English → Tamil → English, completing this demo. Phase 1A remains gated. [Test evidence](TEST_RESULTS.md#supplied-longitude-dasha-demo)

**Current public-case checkpoint, 5 December 2026.** Public case specification PROPOSED. Four outstanding artifact checks completed; acceptance and execution remain gated. [Evidence](../../decisions/ephemeris-candidates.json).

**S0-12 · 4 December 2026.** Product direction recorded: exclude Swiss Ephemeris and pursue Skyfield/JPL on the server. B03 remains open for artifact and rights evidence. Next, document exact releases, kernel provenance, checksums and permitted use. The public case and TC-REF-01 remain unexecuted for independent comparison. [Acceptance criteria](../../decisions/DECISION_REGISTER.md#s0-12-server-side-ephemeris-decision)


The [master prompt](MASTER_PROMPT.md) supplies the current task IDs. Plan v1.3 and SRS v1.1 govern current delivery. S0-04 evidence covers the existing web foundation. Mobile build, accessibility, signing and store evidence remain outstanding for the joint launch. Earlier records used S0-07 for the ephemeris contract (now 06), S0-08 for reference tests (now 07), S0-09 for content (now 08), S0-10 for quality and CI (now 09/10) and S0-11 for sprint review (now the completion report).

| ID | Deliverable | Status | Acceptance evidence |
|---|---|---|---|
| S0-01 | Project documentation and architecture | DONE | Repository guides, diagrams, module map, risks and ADR-0001 |
| S0-02 | Development environment | DONE | Both dependency locks and four-service local Compose setup validated. |
| S0-03 | Backend foundation | DONE | Increment 4 verified OpenAPI 3.1 and rendered operations; migration baseline now available. |
| S0-04 | Web foundation | DONE | Next.js build, English/Tamil shell, readiness fallback, manifest, icons and narrow-screen keyboard navigation verified. |
| S0-05 | Persistence and migrations | DONE | Disposable PostgreSQL upgrade → downgrade → upgrade verified by reading the revision table. |
| S0-06 | Pure calculation domain and ephemeris contract | DONE | Integer domain, exact Dasha durations, calendar stepping and provider contract; no production provider selected. |
| S0-07 | Golden test harness and reference collection | BLOCKED | Golden harness passes known inputs. TC-REF-01 and 19 additional independently sourced profiles remain outstanding. |
| S0-08 | Content provenance and review | DONE | Blank source and versioned human-review templates accompany the intake workflow. Staffing and rights evidence tracked under S0-12. |
| S0-09 | Testing and engineering quality | DONE | Backend, web unit and browser tests, lint, formatting, types, dependency and secret scans executed locally. |
| S0-10 | CI workflows | DONE | CI workflow validated locally with actionlint and equivalent commands. Hosted GitHub run pending publication. |
| S0-11 | Security and privacy | DONE | Threats, data classification, access, redaction, dependencies, recovery and privacy checklist documented. Production/counsel sign-offs pending. |
| S0-12 | Decisions and blockers | BLOCKED | Decision tracking is current. Licence, trusted references, reviewer appointments and applicable sign-offs require external evidence. |

Start with 01/02, then develop 03/04/05. Pair 06 with 07. Run 08 and 12 alongside engineering. Introduce 09/11 controls with each implementation and automate them in 10. Review the checklist in [the completion report](COMPLETION_REPORT.md) before requesting approval.

## Historical increments through 1 December 2026

Earlier release labels below belong to the former baseline.

### S0-03 · Increment 2 · DONE

Shared validation, JSON and HTTP exception handling, request IDs and correlated diagnostics verified. All 32 tests passed, including all nine health regressions. The root AGENTS.md governs the handoff after each increment.

### S0-03 · Increment 3 · DONE

Explicit-origin CORS and response headers verified by the full 61-test suite and live Compose HTTP checks.

### S0-03 · Increment 4 · DONE

OpenAPI 3.1, both documented health operations, Swagger rendering and the S0-05 migration integration passed local verification.

### S0-07 · Increment 2 · BLOCKED

Validate TC-REF-01 using owner-supplied private source evidence and record the status of the remaining D.6 profiles. Coordinate S0-12 licence/advisor decisions before external ephemeris comparison. Owner review precedes Phase 1A.

Intake checkpoint, 1 December: four golden tests passed and 13 of 13 D.1 rows were internally consistent. Independent TC-REF-01 validation remains BLOCKED pending the private source and reviewer evidence. The other 19 D.6 profiles remain outstanding.

S0-07 Increment 2 remains BLOCKED for independent validation. Source preview inspected; 13 position/Pada tuples and the displayed Dasha values corroborate the plan transcription. Await input/settings evidence, permissions and reviewer sign-off. No other D.6 profiles were supplied.
Follow-up: field statuses recorded in the golden manifest; no separate source located and no change to the 19 outstanding profiles or the Phase 1A gate.
The owner designated the existing preview as reference only. S0-07 Increment 2 remains BLOCKED; the case manifest records the evidence scope.

TC-REF-01 is paused pending new primary evidence. The owner confirms the configuration record is currently unavailable.

### S0-12 · Increment 1 · DONE

Prepare an ephemeris licensing options brief using plan M03, the decision register and official provider documentation. This research is unblocked by B02. Record licence routes, evidence, open questions and decision owners. Provider selection, licensing approval and reference validation remain separate gates.

The dated comparison is recorded in the [decision register](../../decisions/DECISION_REGISTER.md#s0-12-increment-1--ephemeris-licensing-options--1-december-2026). The research increment is complete. Provider selection and S0-07 reference validation remain open.

### S0-12 · Increment 2 · DONE

Prepare the owner and counsel review of hosting, distribution, component rights and validation effort. Record available evidence and assign outstanding decisions before provider selection.

The [deployment rights assessment](../../decisions/DECISION_REGISTER.md#s0-12-increment-2-deployment-rights-assessment) records five commercial scenarios, three routes and accountable roles. Provider selection, procurement and independent astronomical verification remain OPEN.

### S0-12 · Increment 3 · DONE

Record the owner's declaration of operator, software and client ownership, and intended deployment scenarios. Request counsel review against that evidence. Completion depends on a dated owner response; unresolved questions retain a decision role.

[Declaration intake](../../decisions/DECISION_REGISTER.md#s0-12-increment-3-owner-declaration-intake) recorded. All five owner dispositions are undeclared. Resume Increment 3 on receipt of the dated owner response; outstanding B03 and B02 decisions remain open.

Blank owner form received. Increment 3 remains BLOCKED pending a populated declaration.

Current checkpoint: [owner response](../../decisions/DECISION_REGISTER.md#current-owner-response) records three intended and two excluded scenarios. The owner supplied 14 January 2027 as the declaration date. Intake complete. B03 remains open pending rights and licensing evidence.

### S0-12 · Increment 4 · DONE

Prepare the component inventory and rights evidence for counsel across the three intended deployment scenarios.

[Inventory and rights questions](../../decisions/DECISION_REGISTER.md#s0-12-increment-4-component-and-delivery-inventory) recorded for all three intended targets and all three candidate routes. B03 remains open.

### S0-12 · Increment 5 · BLOCKED

Owner clarification received 2 December 2026. The full launch is scheduled for 14 January 2027. Native apps obtain results from the ASTRO server and separate customers receive service access only. Outstanding work covers ownership/authority references, artifact inventory and counsel review. See the [current decision register](../../decisions/DECISION_REGISTER.md).

## Proposed independent engineering work · S0-07

Add a repository-local, read-only golden-manifest integrity check. Existing public manifest and fixture files suffice. Validate unique case IDs and local fixture references, and verify blocked or partial records cannot be counted as independently verified without evidence. Cover valid and malformed synthetic records and run the focused regression checks. No provider, birth inputs or private scans are needed.

Integrity implementation DONE. Run the [read-only checker](../../../scripts/check-golden-manifest.mjs) and its focused Node tests. S0-07 independent reference verification remains BLOCKED. S0-12 Increment 5 repository assessment is complete; external title, publisher, signing and release evidence is UNCONFIRMED. Resume Increment 5 with those evidence references. [Results](TEST_RESULTS.md).

### S0-04 mobile foundation follow-up · Increment 1 · Verification BLOCKED

3 December 2026. The web foundation remains DONE. D-19 requires both mobile clients. The planned apps/mobile directory has no implementation in this checkout. Android and iOS export prerequisites failed separately. [Commands and results](TEST_RESULTS.md#mobile-foundation-verification). Sprint 0 and dependent feature work remain gated.

**Proposed Increment 2:** Establish the smallest React Native + Expo + TypeScript shell under apps/mobile. Pin compatible tool and dependency versions with one lockfile, provide a neutral entry point, then verify a clean install, typecheck, resolved Expo config and separate Android/iOS JS exports in development mode. Report native compilation and device testing separately.

### S0-04 mobile foundation follow-up · Increment 2 · DONE

The neutral Expo shell passed a clean npm install, strict TypeScript, resolved config and separate development JS exports for Android and iOS. Native compilation and device execution remain unverified. [Commands and results](TEST_RESULTS.md#mobile-foundation-increment-2).

S0-12 dependency and data provenance verification · PARTIAL. Two candidate wheels matched PyPI. The [artifact manifest](../../decisions/ephemeris-candidates.json) records remaining byte checks. B03 requires full integrity, time coverage, rights and owner approval before the public case.

S0-12 · 5 December retry PARTIAL. Engineering owns four outstanding byte checks; astronomy lead owes exact epoch/configuration, counsel owes per-artifact rights review and owner owes route approval. The public case has not run. [Manifest](../../decisions/ephemeris-candidates.json).

### S0-12 · Public epoch proposal and targeted retry · PARTIAL

5 December 2026. Proposed UTC 2025-01-01T00:00:00Z, Moon 301 from Earth geocentre 399. Four permitted artifact retries failed through curl and Node DNS resolution. Publisher digest entries, Moon/Earth interval coverage and time-table records at the proposed epoch were checked through official HTTPS pages. Local bytes, SPK frame/type, runtime compatibility and counsel/owner dispositions remain outstanding. [Evidence and role routing](../../decisions/DECISION_REGISTER.md#public-epoch-proposal-and-targeted-retry--5-december-2026).

**Next S0-12 provenance follow-up:** Retrieve the four pinned artifacts when official HTTPS access is available, compare publisher digests and inspect SPK/time metadata without installation or calculation. Acceptance requires matched available digests or an explicit evidence gap, target/centre segment metadata, valid pinned time records, counsel's rights disposition and the owner's dated route approval. Keep unresolved items blocked and preserve the current server-side direction.

5 December 2026: owner requested that independent engineering proceed while licensing review is deferred. Prepared and structurally checked an unsubmitted single-epoch Horizons vector request against the manifest. Public comparison, release rights and production approval remain pending. [Horizons API parameters](https://ssd-api.jpl.nasa.gov/doc/horizons.html).

### S0-07 · M03 synthetic comparison harness · 5 December 2026

COMPLETED for synthetic comparisons. Exact circular longitude differences use inclusive configurable D.5 limits. Incomplete or incompatible metadata yields a field-level failure before arithmetic. All 23 focused cases and 88 backend tests passed. Independent profile collection, TC-REF-01, S0-12 rights and provider approval, and Phase 1A remain gated. See [test evidence](TEST_RESULTS.md#m03-synthetic-comparison-verification).

5 December 2026, S0-12 provenance recheck. Fresh official downloads reproduced all four pinned byte counts and local SHA-256 values. NumPy matched the recorded PyPI SHA-256 and DE440s matched the recorded NAIF MD5. Publisher checksums for the time tables remain unconfirmed. The kernel segments and both time tables cover the proposed epoch. B03 remains OPEN for runtime compatibility, astronomy review, counsel disposition and dated owner route approval. [Verification](TEST_RESULTS.md#s0-12-four-artifact-provenance-recheck).

5 December 2026. S0-12 public-case configuration desk review complete. B03 remains OPEN. Astronomy lead to sign off time conversion, fixed-frame geometry and diagnostic tolerance; runtime evidence, counsel and owner dispositions remain pending. [Review and acceptance evidence](../../decisions/DECISION_REGISTER.md#s0-12-public-case-configuration-review).

5 December 2026, S0-12. B03 open. All four astronomy-lead dispositions await a dated evidence reference. Runtime, licensing and owner approval remain open. [Disposition intake](../../decisions/DECISION_REGISTER.md#s0-12-astronomy-lead-disposition-intake).

5 December 2026. S0-12. Dated AI dispositions recorded: time REVISE, frame and tolerance ACCEPT, remote solution UNRESOLVED. B03 remains open for accountable adoption, runtime evidence, counsel and owner route approval. [Reviewer evidence](../../decisions/DECISION_REGISTER.md#s0-12-dated-ai-technical-review).

5 December 2026. S0-04 mobile follow-up Increment 3 completed. The Android/iOS home screen switches between English and Tamil using the existing web titles. The selected language lasts for the current session. Next proposed Increment 4 is device accessibility verification of this screen with large text and a screen reader.

S0-04 mobile Increment 4, 5 December 2026. PARTIALLY COMPLETED. English/Tamil controls have explicit accessible names. Android Expo Go development server and component checks passed on the host. Physical Android interaction, large text, focus and TalkBack: USER VERIFICATION REQUIRED. iOS device and VoiceOver: UNVERIFIED. Phase 1A remains gated.

5 December 2026. S0-04 mobile Increment 4 remains PARTIALLY COMPLETED. Android owner recording confirms Expo Go displayed ASTRO and switched English to Tamil and back. Both buttons remained visible at the recorded font setting. Maximum-font reachability, TalkBack and keyboard focus remain unverified; iOS VoiceOver remains unverified.

S0-04 mobile Increment 4 remains open after the [Android accessibility recheck](TEST_RESULTS.md#s0-04-android-accessibility-recheck). Await actual device observations before closing or fixing a defect.

5 December 2026, S0-04 mobile Increment 4. PARTIALLY COMPLETED. Android launch, bilingual headings, large-text reachability and layout, and TalkBack control and selection announcements passed on the owner's phone. Logical focus order remains unverified; hardware keyboard results and maximum-font confirmation are outstanding. iOS VoiceOver remains unverified. [Device evidence](TEST_RESULTS.md#s0-04-android-device-results-reported-by-owner).

5 December 2026. S0-04 mobile Increment 4 remains PARTIALLY COMPLETED. Android selection verified for both languages. Expo Go provides a Tools button; Image attribution, reverse traversal and post-switch focus await device observation. Prior Android passes stand. iOS VoiceOver unverified. [TalkBack evidence](TEST_RESULTS.md#s0-04-android-talkback-selection-and-overlay).

S0-04 Increment 4 remains partial. With Tools disabled, only "astra" was reported. Await a one-finger swipe result to distinguish an initial announcement from stalled navigation. [Device evidence](TEST_RESULTS.md#s0-04-android-talkback-selection-and-overlay).

S0-04 Increment 4. Android tester reached Tamil and selected English by TalkBack swipe with Tools disabled. Exact traversal order and focus after activation remain open. [Device evidence](TEST_RESULTS.md#s0-04-android-talkback-selection-and-overlay).

S0-04 Increment 4, Android TalkBack (Tools disabled). User-verified PASS: immediately after selecting Tamil, focus stayed on the Tamil button. Exact reverse traversal order remains unverified. Earlier passes stand; iOS VoiceOver remains unverified.

S0-04 mobile Increment 4. Android reverse traversal passed for both tested left swipes from selected Tamil through English to the Tamil heading. Post-switch focus retention was previously verified. Exact maximum-font setting and hardware keyboard testing remain unconfirmed; iOS VoiceOver remains unverified.

5 December 2026. S0-09 mobile language-switch regression completed. From apps/mobile, npm.cmd test passed (1 test, 0 failures) and npm.cmd run typecheck passed. The owner reports Android font/display and physical-keyboard passes. Prior TalkBack observations stand. iOS VoiceOver remains UNVERIFIED.

S0-10 mobile CI integration completed locally. The independent Node 24 mobile job uses apps/mobile/package-lock.json and runs npm ci, npm test and npm run typecheck. Hosted GitHub Actions remains UNVERIFIED. Phase 1A remains gated.

5 December 2026. S0-09 mobile audit triage completed. Three moderate package entries trace to two minimatch advisories through Expo fingerprinting. Remediation remains open with engineering pending a compatible upstream release or separately validated override. [Audit evidence](TEST_RESULTS.md#s0-09-mobile-dependency-audit-triage).

6 December 2026. S0-09 isolated compatibility check completed. Fingerprint-scoped minimatch 11.0.10 preserved tested behavior and audited clean. Adoption is pending; the project lockfile still resolves 10.2.6.

6 December 2026. S0-09 mobile audit remediation completed locally. Scoped override adopted, zero audit findings, unchanged fingerprint and both development exports passing. Track upstream support for removal. [Verification and removal criteria](TEST_RESULTS.md#s0-09-mobile-override-adoption).

6 December 2026. S0-10 hosted mobile CI VERIFIED for push commit 327312ea998acccdcd2458e3e0120492edfa6c01 containing the scoped override and regenerated lockfile. [Foundation run 21](https://github.com/Nithujans/astro-devotional-companion/actions/runs/47608943704), [mobile job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/47608943704/job/145953919254): SUCCESS. Step 4 npm ci, step 5 npm test and step 6 npm run typecheck each completed successfully.
S0-12 update, 6 December 2026: [client-only counsel follow-up](../../compliance/CLIENT_ONLY.md#counsel-disposition) received for hosted use and conditional browser notice. Final client artifact evidence and broader commercial review remain open.
7 December 2026 — S0-07 Increment 2: [reviewer handoff prepared](../../../data/golden-tests/REFERENCE_INTAKE.md#reviewer-handoff--7-december-2026). Reviewer appointments and original source intake remain open. TC-REF-01 is blocked; 19 additional profiles are outstanding.
8 December 2026 — S0-07: BPHS Venus/Venus duration and Patel D9 sign table passed. Coverage is limited to duration and deterministic sign mapping. Independent profile and reviewer gates remain open.
8 December 2026 — S0-07: BPHS Mrigasira time-based example reviewed. Printed balance reproduced from the ghati/pala pairs despite two inconsistent intermediates. A longitude-based reference is still needed to test ASTRO birth_balance. See [source review](TEST_RESULTS.md#s0-07--bphs-mrigasira-birth-balance-8-december-2026).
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

9 December 2026 · S0-09 mobile invalid-input regression complete. S0-04 iOS VoiceOver remains OPEN / UNVERIFIED pending device or simulator access. [Test evidence](TEST_RESULTS.md)

9 December 2026 · S0-09 mobile calculator retry regression complete. English and Tamil failure messages, preserved longitude and successful manual retry verified. [Results](TEST_RESULTS.md)

9 December 2026 · S0-09 web recovery increment complete. Edge verified bilingual 503 handling, retained input and successful retry. [Test evidence](TEST_RESULTS.md)

9 December 2026 · S0-10 complete local web browser suite PASS, three tests in one Edge run. Hosted verification for the expanded suite remains open. [Test record](TEST_RESULTS.md)

9 December 2026 · S0-10 hosted browser verification OPEN. [Foundation run 33](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48146229242) matched commit 52ebc510a945a81e1d519d168de269b8b29f2782. The [integration job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48146229242/job/147760832106) stopped at the web formatting check before Playwright.

9 December 2026 · S0-10 web formatting remediation passed locally. Next: verify all three hosted browser outcomes on the published fix. [Test record](TEST_RESULTS.md)

9 December 2026 · S0-10 hosted browser verification COMPLETE. [Foundation run 35](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48244174937), commit f39bf153d636b2dced6fc81a3849696c992a5e9c. The [integration job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48244174937/job/148098436184) passed web formatting and all three Playwright tests in 8.3 seconds.

9 December 2026 · S0-10 backend formatting remediation passed locally. [Run 35 backend log](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48244174937/job/148098436280) flagged only tests/golden/test_book_calculations.py. Ruff 0.17.6 from uv.lock formatted that file. Hosted verification of the fix is pending; commercial release eligibility remains open.

9 December 2026 · S0-10 hosted backend Ruff fix VERIFIED. [Foundation run 37](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48253956641) for commit 711c126fb40aa4ba5758fbba434457a3aa7a06b0: [backend job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48253956641/job/148130944466) completed successfully. Ruff reported 20 files already formatted. Commercial release eligibility remains open.

9 December 2026 · S0-10 reconciled [foundation run 37](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48253956641). Backend, integration, mobile and secrets passed. Commercial release eligibility failed. Sprint 0 remains partially completed; see the [completion report](COMPLETION_REPORT.md).

9 December 2026 · S0-12 archive reconciliation complete. Final artifact traces, applicable notice delivery and scoped review remain open by package. [Release checklist](../../compliance/RELEASE_CHECKLIST.md)

9 December 2026 · S0-12 [web candidate trace](../../compliance/evidence/web-deps-e868059/REPORT.md). Three dev dependencies confirmed at build time. Standalone package files absent; bundled retention remains unverified in the server and browser. Commercial release remains blocked.

9 December 2026 · S0-12 [private webpack trace summary](../../compliance/evidence/web-deps-e868059/private-build-summary/REPORT.md): three exact lint-tool packages absent from the node and browser compiler graphs. All 23 compiler JS chunks matched the original candidate. Unmatched generated artifacts remain unverified. Commercial release remains blocked.

9 December 2026 · S0-12 recorded three [inventory dispositions](../../compliance/RELEASE_CHECKLIST.md) for candidate e868059. Verified exclusion covers 7 server and 16 browser webpack chunks. Copied or unmatched artifacts lacking provenance remain UNVERIFIED.

9 December 2026 · S0-12 [copied polyfill evidence](../../compliance/evidence/web-deps-e868059/POLYFILL.md). Runtime bytes match both exact upstream npm archive members. The three lint packages have no identified source import or declared runtime dependency path; embedded-code attribution remains UNVERIFIED. Release gate active.

9 December 2026 · S0-12 [polyfill reproduction](../../compliance/evidence/web-deps-e868059/POLYFILL.md). Both upstream-source builds matched the candidate chunk SHA-256. All three tooling packages are VERIFIED EXCLUDED as modules of this polyfill. Other unresolved artifact dispositions and the commercial release gate remain open.

9 December 2026 · S0-12 [launcher provenance](../../compliance/evidence/web-deps-e868059/LAUNCHER.md). The upstream Next.js 16.4.6 generator and candidate config reproduced all 7,878 bytes of server.js. Runtime dependency attribution remains separately scoped. Release gate active.

9 December 2026 · S0-12 [server manifest replay](../../compliance/evidence/web-deps-e868059/SERVER_MANIFESTS.md). Both candidate build outputs reproduced byte-for-byte. The runtime ships the middleware build manifest; the interception rewrite manifest is build-only at the traced path. Commercial release gate active.

9 December 2026 · S0-12 [browser manifest verification](../../compliance/evidence/web-deps-e868059/BROWSER_MANIFESTS.md). Shipped SSG bytes matched across build-ID directories; build manifest generator replay reproduced both distinct digests. Release gate active.

## Internal M05 Mahadasha sequence

9 December 2026

Internal M05 backend increment completed for supplied longitudes. The sequence endpoint covers the current balance and eight full periods. [Tests and API example](TEST_RESULTS.md#internal-m05-mahadasha-sequence). Further S0-12 verification is paused at owner request.

## S0-12 targeted JyotishGanit accuracy evaluation · 9 December 2026

Evaluation completed; integration blocked. Evaluated 0.1.7 through the normal birth-chart API against Swiss/Moshier reference positions and an explicitly identified mathematical Dasha oracle. Eight synthetic fixtures and two identical runs are saved. No production pin was made. Next accuracy step is resolution of frame consistency, Dasha conventions and external date references, historical time handling and required kernel coverage. Wider deferred compliance work was not resumed. [Results and reproduction](../../../tools/jyotishganit-evaluation/REPORT.md).
