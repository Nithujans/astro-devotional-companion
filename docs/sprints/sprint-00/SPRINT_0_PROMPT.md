# ASTRO — Codex Sprint 0 Execution Prompt

**Delivery baseline v1.3 — 2 December 2026.** One complete public launch of all 35 modules (M01–M35), including all specified advanced features, on web/PWA, Android and iPhone/iOS. Mobile uses React Native + Expo + TypeScript; web uses React/Next.js; backend uses Python/FastAPI. Internal milestones organize development only. Research-marked details require approved specifications and validation before launch. A separate macOS desktop app is not included.

**Source baseline:** *Devotional Companion App: Final Project Plan* v1.3, dated 2 December 2026  
**Authorisation:** Start Sprint 0 implementation in the connected repository. Complete foundation prerequisites before dependent feature implementation.

## Codex: start here

You are the engineering agent executing Sprint 0 of ASTRO. **Read `AGENTS.md` first**, then `docs/project/Devotional_Companion_App_Final_Project_Plan.md`, `docs/project/ASTRO_Corrected_Project_Understanding_Report.md` (if present), and `docs/architecture/DIRECTORY_STRUCTURE.md` (if present). The v1.3 original project plan is authoritative. Do not assume the files exist merely because they are mentioned in this prompt.

### First action — inspect, do not overwrite

1. Inspect current directory, Git root, active branch, `git status`, recent commits, existing applications, package manifests, configurations, workflows and tests.
2. Locate authoritative project documents. If not in repo, report which are missing and use only available verified requirements. Do not regenerate the plan from memory.
3. Identify user changes and avoid overwriting them. Don't create a nested `astro/` folder when the repository root is already ASTRO.
4. Produce a brief actual-state report and requirement-linked Sprint 0 execution order.
5. Then implement **Batch A: repository/docs/development foundation**, keeping changes small and reviewable. You are authorised to proceed with safe, reversible tasks and run tests; require explicit approval for destructive operations, changes to remote/production infrastructure, paid services, external publication or material unresolved decisions.

## Sprint 0 scope, sequencing and deliverables

| Work item | Deliverable | Requirement/evidence | Completion condition |
|---|---|---|---|
| S0-01 | Repo inventory, requirements traceability, issue/decision/blocker registers, architecture overview, README and developer instructions | Plan §§3–6, M30–M31, Appendix L | Existing work preserved; traceable Sprint 0 board and ADRs |
| S0-02 | Monorepo foundation, development `.env.example`, `.gitignore`, local setup instructions, initial containers | M31; §3.3 | Repeatable developer setup; no secrets committed |
| S0-03 | Minimal FastAPI app, API v1 mounting, structured errors/logs, liveness and readiness checks | §3.3, M26/M31 | Backend starts and health/readiness tests prove dependencies |
| S0-04 | Minimal Next.js/TypeScript app and PWA-ready foundation; accessible neutral placeholder | D-19, §3.3, M32 | Frontend starts and builds; foundation shells only; feature implementation follows prerequisites |
| S0-05 | PostgreSQL/Redis local infrastructure, ORM and reversible migrations foundation | §3.3, M31 | Database and Redis connections tested; migration run verified |
| S0-06 | Pure sign/Nakshatra/Pada core and Dasha maths, independent of HTTP/DB/ephemeris | M03 FR-03.15, M05–M06, Appendix A.6/D.2/D.4 | Golden and boundary tests green where expected values are independent of unavailable reference inputs |
| S0-07 | Ephemeris adapter interface and independent validation plan; provider/licence decision record | M03, D-02, Appendix D.1/D.5/D.6 | Interface and investigation recorded; never claim source chart validated without confirmed inputs/licence |
| S0-08 | Golden/reference fixture format; collect and document TC-REF-01 input gaps + 19 additional profiles worklist | Appendix D | Test harness executable; missing profiles marked blocked, not fabricated |
| S0-09 | Source/reviewer catalogue schemas/templates, rights workflow and initial research intake checklist | R1/R2/R5/R7, M09–M11, Appendix G/L | No canonical AI-generated text; source records/reviewer assignments tracked honestly |
| S0-10 | GitHub CI, lint/type-check/test commands, dependency/secret scanning, basic threat model | M25/M26/M30/M31 | Checks actually run locally and/or remotely; results reported |
| S0-11 | Sprint review, test evidence, unresolved decisions and go/no-go before the complete launch | §6, Appendix L | Written completion report distinguishing engineering-ready from stakeholder-blocked |

**Execution order:** S0-01 → S0-02 → (S0-03, S0-04, S0-05) → (S0-06, S0-07, S0-08) → S0-10 → S0-11. Start S0-09 in parallel; content verification and rights clearance are a longer critical path. Do not implement all tasks in a single monolithic edit; complete batches, test, then continue.

## Architecture and folder requirements

Follow `DIRECTORY_STRUCTURE.md`: root `.github`, `apps/backend`, `apps/web`, future `apps/mobile`, `packages`, `data`, `content`, `infrastructure`, `docs`, `scripts` and `tests`. M01–M35 have mapped homes, but **create only Sprint 0 directories** and source files needed now; avoid mass-generating empty services. App modules must not import one another through accidental circular dependencies. Keep the core calculations in a pure domain package and any ephemeris library behind an adapter.

Baseline technologies **fixed by plan**: FastAPI/Python modular monolith, Next.js/React PWA plus React Native/Expo mobile, PostgreSQL, Redis, S3-compatible later storage. Reasonable choices **proposed for this sprint**, to confirm against existing lockfiles: TypeScript, SQLAlchemy/Alembic, Pydantic, Pytest, Ruff, mypy, Vitest, Playwright, GitHub Actions, Docker Compose. Prefer supported, compatible stable versions. Record decisions and avoid needless complexity.

## Mathematical and validation specification — must implement faithfully

**Representation and constants** (M03/M06):

```python
FULL_CIRCLE_MAS = 1_296_000_000
SIGN_MAS        =   108_000_000
NAKSHATRA_MAS   =    48_000_000
PADA_MAS        =    12_000_000
```

- Normalize longitude in `[0, FULL_CIRCLE_MAS)` including negatives and wraparound.
- Round external degree→integer mas **half-up** (explicit decimal semantics), then use integer division: `raasi = lon // SIGN_MAS + 1`, `nakshatra = lon // NAKSHATRA_MAS + 1`, `pada = (lon % NAKSHATRA_MAS) // PADA_MAS + 1`.
- Exact boundary belongs to the new segment. Display degrees-minutes-seconds by truncating whole seconds, never rounding a result into the following sign; include near-boundary case `29°59′59.9″`.
- Test 0, last mas, exact and one-mas-before/after sign/Nakshatra/Pada boundaries, wraparound, invalid/NaN inputs and at least 100 deterministic longitude cases. Use source Appendix A tables only for approved identifiers; Tamil spellings need review.
- Keep Janma (birth) Moon calculations distinct from daily Moon. Unknown birth time is a range under BR-02.1, not invented noon; this may be documented/test-planned but the full profile API is complete launch.

**Vimshottari** (M05, D-07, Appendix A.6/D.2): Ketu 7, Venus 20, Sun 6, Moon 10, Mars 7, Rahu 18, Jupiter 16, Saturn 19, Mercury 17; total 120 years. Derive lord from birth Nakshatra, balance = remaining exact fraction of the Nakshatra × that lord's years. Separate the *first partial balance* from *whole-calendar-year step* of subsequent complete Mahadashas. Never introduce a 365.25-day convention as default without documented change approval. TC-DASHA-01 Moon **28°13′08″ Aquarius** is **1,181,588 arcseconds**; **Purvabhadra Pada 3**, Jupiter balance ≈ 6y1m19–20d (±1d interim). Sample **end** dates: Jupiter **20 May 2009**, Saturn **20 May 2028**, Mercury **20 May 2045**, Ketu **20 May 2052**, Venus **20 May 2072**, Sun **20 May 2078**, Moon **20 May 2088**, Mars **20 May 2095**, Rahu **20 May 2113**. Those nine dates are not start dates. Source birth instant is inferred, not verified; design fixture statuses so exact dependent assertions are pending/blocked rather than falsely green. For exact scheduled-date tests, use explicitly labelled synthetic inputs, and compare source sample only where enough inputs are confirmed.

**Ephemeris and nodes:** Licence route (Swiss Ephemeris AGPL/Professional versus validated JPL-data alternative) is pending; no assumption that AGPL use is suitable for a closed-source network application. D-02 node type is unresolved: record a mean/true comparison plan once TC-REF-01 birth instant and conditions are confirmed; advisor sign-off needed. TC-REF-01 approximately 31 March 2003 is an **inference**, not a validated exact instant or place. Do not fabricate other 19 profiles. Tolerances: vs ephemeris 0.001°, independent trusted software initial 0.01° (explain conventions), Panchang transitions 1 minute once in scope. No ephemeris position bin caching. Version configuration and inputs for reproducibility.

## Content foundation — no shortcuts

Prepare a private-source metadata template including title, author/compiler, edition, publisher, year, language/script, chapter/page/verse, rights holder, permission and permitted uses, restrictions/recension, provenance, source-file reference, reliability notes, verification date, verifier and reviewer qualifications (M10). Scans/PDFs are **not** public. Define M11 states in full: `DRAFT → SUBMITTED → IN_REVIEW → NEEDS_CHANGES → APPROVED → PUBLISHED → SUPERSEDED/ARCHIVED`, with `REJECTED` terminal for a version and approved transitions enforced later. Source-linked rights checks; independent double transcription or two-edition diff; Vedic second reviewer; researcher cannot approve own submission; creator cannot publish; immutable published canonical text; audit logging. Transliteration/translation are separate human-reviewed versioned records. For this sprint, prepare **metadata/templates/worklist only**, unless actual human-supplied text, rights and reviewers are confirmed. Start tracking first 50 source records as **target**, not fabricated achievement; 50 *published* rights-cleared prayers is a **complete launch** gate, not proof Sprint 0 is complete.

## Decision register and non-code blockers

Carry forward *resolved* D-01 Lahiri; D-03 advanced outer planets; D-04 versioned combustion table; D-06 day-range unknown birth time; D-07 whole-calendar-year full Dasha periods; D-10 Drik one region; D-19 web/PWA + Android/iOS together; D-21 neutral Dasha positioning (advisor wording sign-off). D-08 is closed. Confirm baseline/owner acceptance in Sprint 0 where plan says so, without treating resolved defaults as newly open.

Track open D-02, D-05, D-09, D-11, D-12, D-13, D-14, D-15, D-16, D-17, D-18, D-20 and D-22 with owners and deadlines per plan Section 4. Prioritize **D-02 and ephemeris licence** for M03; **D-15** before infrastructure location; **D-14** before user signup; **D-09** before language feature; **D-16** before publishing; **D-22** before complete launch sunrise. Resolve each decision before its dependent implementation and all launch blockers before release. Legal obligations require appropriate counsel review, not invented confirmation.

## Security, privacy and release behavior

Use dummy fixtures (no real DOB, account records, secret tokens, copyrighted source books). No live account signup/payment during Sprint 0. Include secret scanning and no secrets in logs. Develop on local containers; no cloud production deployments, billing integrations or paid services. Development/staging/production separation is planned; deployment and data-residency choice needs approval. Make CI deterministic, include a migration smoke test where feasible, and report what was actually run.

## Required documentation

Create or update, preserving existing history:

```text
docs/PROJECT_STATUS.md
docs/architecture/ARCHITECTURE.md
docs/architecture/DIRECTORY_STRUCTURE.md
docs/decisions/DECISION_REGISTER.md
docs/decisions/ADR-0001-foundation.md
docs/requirements/TRACEABILITY_MATRIX.md
docs/sprints/sprint-00/TASKS.md
docs/sprints/sprint-00/BLOCKERS.md
docs/sprints/sprint-00/TEST_RESULTS.md
docs/sprints/sprint-00/COMPLETION_REPORT.md
```

Track each item as `NOT_STARTED`, `IN_PROGRESS`, `DONE` or `BLOCKED` with evidence. Maintain separate engineering completeness and non-code readiness gates. Do not claim Sprint 0/complete launch readiness while the licence, reference validation, required tradition advisor/reviewers or applicable decision sign-offs are missing.

## Per-batch response format

1. **Inspected:** root/branch/status and relevant source filenames (truthful).
2. **Requirements:** precise plan section/FR/BR/AC IDs addressed.
3. **Changed:** files with one-line purpose; no irrelevant changes.
4. **Verified:** exact commands and pass/fail/skip/block counts; identify environment limitations.
5. **Decisions and risks:** pending approvals and their affected tasks.
6. **Next:** one small safe development batch, and an optional suggested commit message.

**Start now with repository inspection, S0-01 and the minimal reversible S0-02 foundation.** Do not run `git reset --hard`, destructive migration, `git push --force`, deploy, publish content or charge money. If remote/terminal filesystem access is absent, state it, provide reviewable patches instead, and never claim they were applied.
