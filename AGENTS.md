# ASTRO — Codex Repository Instructions

> Scope: repository-wide instructions for Codex. Read this file at the beginning of every task. This file governs **how to work**, not permission to implement all planned functionality.

## 1. Product and source of truth

ASTRO is a **personalised devotional companion**, not a fortune-telling app. It serves human-verified traditional prayers/stotras/suktams/mantras and approved, sourced recommendations; astronomical and Vimshottari Dasha information is displayed only as neutral, reproducible calculated data.

**Priority order:**
1. `docs/project/PROJECT_PLAN.md` — *Devotional Companion App: Final Project Plan*, **v1.2, 29 November 2026**, authoritative baseline including R1–R8, M01–M35, FR/BR/AC IDs and appendices.
2. Approved, dated entries in `docs/decisions/DECISION_REGISTER.md` and architecture decision records (ADRs), **only where they do not silently override the plan**.
3. `docs/project/PROJECT_UNDERSTANDING.md` — corrected explanation/working interpretation; not a replacement for the plan.
4. `docs/sprints/sprint-00/SPRINT_0_PROMPT.md` and sprint task files — execution instructions, constrained by items above.

If a named source file is absent, report that fact. Do not invent its content or claim it was reviewed. A conflict must be recorded with the exact source section/identifier; unresolved changes need owner approval. Do not copy a second competing copy of the plan over an existing version without verifying content.

## 2. Non-negotiable requirements

- **R1–R2:** Never generate, reconstruct, correct, complete, or translate canonical devotional text using AI. Do not publish without a rights-cleared, human-verified edition, passage location, review and text-integrity check (independent double entry or independent edition diff). No fabricated prayers, sources, citations, approvals or reviewer identities.
- **R3:** No predictions, horoscopes, fear or promise of outcomes. All calculated period/status copy stays neutral; apply Appendix I copy review.
- **R4:** Every astronomical/period display is labelled with relevant calculation convention/version and timestamp.
- **R5:** Approved canonical text is immutable; changes create a reviewed version. Translation/transliteration are separate reviewed versioned records.
- **R6–R7:** Source authenticity is not proof of efficacy. No automatically inferred parihara based on birth attributes. Recommendations use only approved/versioned/source-backed rules; no sale or medical/financial claims tied to remedies.
- **R8:** Minimise, protect, export and delete user data; follow M25 and counsel-confirmed obligations. Do not use real birth details, credentials or source books in test fixtures.

## 3. Product scope and stage gates

- **Current authorised stage: Sprint 0 only.** Set up foundation and pure calculation tests. Do not build Phase 1A user features, Phase 1B viewers, payments, native mobile, charts, audio or parihara without explicit subsequent permission.
- **1A:** free devotional core loop; **1B:** planetary/Dasha/Panchang viewers; **1C:** monetisation subject to its four gates; **2/3:** future enhancements. The Sprint 0 **Dasha mathematics** is not permission to build the M05 user-facing Dasha viewer (1B).
- Content sourcing/reviewer recruitment starts in parallel with engineering, but unverified prayer text does **not** enter the public app.

## 4. Baseline stack and architectural constraints

- Python + FastAPI **modular monolith**, PostgreSQL, Redis, S3-compatible storage; React/Next.js **installable PWA first**; Phase 2 native-app selection remains separate.
- Preserve separation among ephemeris adapter, pure calculation domain, prayer/content workflow, approved recommendation rules, API, persistence and UI.
- Proposed implementation tools (not original plan decisions): TypeScript, SQLAlchemy/Alembic, Pydantic, Pytest, Ruff, mypy, Vitest, Playwright, Docker Compose, GitHub Actions. Check existing repo and compatibility before adopting; record ADRs for significant choices.
- Prefer small, testable, reversible changes over broad scaffolding. Do not generate all 35 module implementations now. The directory blueprint is in `docs/architecture/DIRECTORY_STRUCTURE.md`.
- Use versioned migrations and explicit configuration; no secret values in source control. Use `.env.example` with dummy placeholders only. Do not run destructive commands or rewrite existing work silently.
- Cache Panchang **day results** as the plan allows; do **not** cache ephemeris positions in coarse time bins (M03 FR-03.14).

## 5. Astronomy correctness rules

- Longitude domain: integer **milli-arc-seconds (mas)**, normalize to `[0, 1_296_000_000)`; full circle `1_296_000_000`, sign `108_000_000`, Nakshatra `48_000_000`, Pada `12_000_000` mas. Convert ephemeris values with **round-half-up**, then use integer division; display **truncate** arc-seconds, never round into the next sign (M03/M06).
- Janma Raasi and Nakshatra use the **birth Moon**, distinct from the daily Moon. Exact start-boundary belongs to the segment beginning there. Include wraparound and ±1 mas cases, not just approximate decimal-degree boundaries.
- D-01 Lahiri, D-03 outer-planet handling, D-04 orbs, D-06 unknown-time **day range**, D-07 display/calendar-year arithmetic, D-10 Drik one-region initial convention, D-19 web/PWA first and D-21 neutral wording are **resolved defaults**, subject to stipulated confirmation/sign-off; do not reopen casually.
- **D-02 mean/true node is OPEN** pending tests and tradition-advisor decision. Ephemeris licence/provider choice is OPEN. An unlicensed or unvalidated provider is not production-ready.
- **TC-REF-01** lacks confirmed time/place/ayanamsha. Its inferred ~31 March 2003 date is **not a verified test input**. Do not mark astronomical accuracy green with it. Collect at least 20 trusted reference profiles as specified in Appendix D.6; do not invent them.
- **TC-DASHA-01:** Moon 28°13′08″ Aquarius = 1,181,588 arcseconds = 1,181,588,000 mas; Purvabhadra Pada 3, initial Jupiter balance approximately 6y 1m 19–20d, subject to unresolved balance conversion/rounding (±1 day interim). **20 May 2009 is first Mahadasha END**, followed by 20 May 2028, 2045, 2052, 2072, 2078, 2088, 2095 and 2113. D-07's whole-calendar-year stepping for full periods does **not** settle initial-balance rounding. Do not infer the original birth instant as confirmed. Mark date-dependent exact-case tests blocked/pending where source inputs are insufficient; test the independently knowable integer and duration mathematics.
- Tolerances: engine vs ephemeris 0.001°; independent software initially 0.01° with documented convention differences; Panchang transitions 1 minute, when those later features are introduced. Do not claim independent validation absent the actual comparisons.

## 6. Decisions that must not be silently made

Track owners, state, evidence and blocking phase in the decision register. In particular: D-02 node; D-05 house system (Phase 2); D-09 Tamil transliteration; D-11/12 payments; D-13 subscription/refund and account-deletion grace (1A); D-14 minor/parental consent (M01); D-15 India residency (infrastructure); D-16 restricted content; D-17 parihara; D-18 support impersonation (M23); D-20 offline reading; D-22 sunrise standard (1B). D-08 is **closed**. Source plan Section 4 is canonical; don't mistake confirmation of resolved defaults for a new decision. Phase 1A registration must be 18+ until an approved verifiable parental-consent flow exists per M25; counsel verifies legal positions.

## 7. Repository workflow and safety

1. Before each batch: inspect repository/branch/status, relevant files, existing tests, lockfiles and local instructions. Preserve user edits. Identify precise requirement IDs and acceptance criteria.
2. Make a small plan and implement only the scoped change. Do not install paid services, expose data, force-push, deploy or change production systems without approval.
3. Run focused tests, then relevant broader checks. Never present an unexecuted test as passed. Note test environment limitations separately.
4. Review diff for secrets, invented devotional content, inaccurate mathematical assertions, overbroad changes and license incompatibility.
5. Report files changed, commands/tests with actual results, outstanding risks, blocked acceptance items and a suggested commit message. Commit/push only when authorised by the current task/environment.
6. Keep `docs/PROJECT_STATUS.md`, `docs/sprints/sprint-00/TASKS.md`, `TEST_RESULTS.md`, `BLOCKERS.md`, and the decision and traceability registers current. If those files do not exist, create minimal truthful starting versions in Sprint 0.
7. Use meaningful issues/PRs and audit trails for material decisions. Avoid committing proprietary PDFs/scans or sensitive data; source-catalog references may point to access-controlled storage.

## 8. Test and completion definitions

- Keep unit tests pure and deterministic. Separate unit, integration, golden/reference and end-to-end suites. Prefer fake provider fixtures only for interface tests; label them **synthetic**, never verified astronomical references.
- Trace each tested rule to the original FR/BR/AC or Appendix D item. Include boundary and regression tests.
- A task is **done** only when relevant code/docs exist, applicable checks execute and pass, and outstanding limitations are reported. **Blocked** is not **passed**.
- Sprint 0 is not complete until engineering foundation and its defined evidence pass *and* mandatory non-code gates (reference data, advisor/reviewer staffing, ephemeris licensing/route and convention approvals) are recorded. A technically passing CI pipeline alone does not authorise Phase 1A.

## 9. Codex response contract

For each implementation batch reply concisely with: **scope & source IDs → changes → tests (command/result) → blockers/decisions → next small task**. Do not claim to have accessed a repo, run commands, created files or confirmed an external fact without evidence. Ask only about a genuinely blocking choice; proceed with independent safe work where possible.

## Mandatory Next-Step Recommendation

After every ASTRO development task, increment, or batch, the final response MUST include a section titled **Next Development Step**.

1. State whether the current task is COMPLETED, PARTIALLY COMPLETED, or BLOCKED. Support the status with actual implementation and test evidence, including which checks ran and any verification gaps.
2. Identify the exact next task ID and increment from the approved Sprint 0 task board.
3. Explain what the next increment will implement and why it follows from the current results.
4. List its dependencies, prerequisites, and unresolved blockers.
5. Provide clear, verifiable acceptance criteria for the next increment.
6. Include a complete, copy-ready Codex prompt for starting that increment.
7. Keep the recommendation within the current sprint unless the sprint completion criteria have been satisfied and the project owner has approved the next phase.
8. Update `docs/PROJECT_STATUS.md` and the relevant sprint tracking documents to reflect actual progress.

If the current task is incomplete, recommend the next logical increment or remediation task. Never skip ahead. Never claim tests, commits, deployments, or stakeholder approvals occurred without evidence.

Never automatically begin the next increment. Recommend it, provide its prompt, then stop for review.

## Token-Efficient Development Protocol

1. Read `AGENTS.md` and the current sprint board first. Consult the project-plan sections, source files and ADRs relevant to the task. Expand the review when a dependency or conflict requires it. Follow the source precedence in §1.
2. Avoid repeated summaries of the project architecture or history.
3. Keep plans and implementation reports concise. Report relevant excerpts, changed behavior and test outcomes. Avoid printing complete source files, large diffs, dependency listings or successful test logs.
4. Inspect relevant directories first. Use targeted searches and bound command output.
5. Implement the smallest complete, maintainable increment. Avoid speculative features and unnecessary refactoring.
6. Run focused tests during development, then the required regression suite and quality checks before declaring completion.
7. Never skip security, validation, regression or acceptance tests to save tokens. Existing implementation-quality and production-readiness requirements apply in full.
8. Fix in-scope failures. Report unresolved failures and their impact accurately.
9. Update the existing project status and sprint tracking documents concisely, preserving prior information.
10. Include **Status**, **Changes**, **Tests**, **Blockers** and **Next Development Step** in final development responses.
11. Follow the Mandatory Next-Step Recommendation above. Give the exact next task ID and increment, objective, prerequisites and acceptance criteria. Include a concise, copy-ready Codex prompt of approximately 100–200 words.
12. Keep each task prompt specific to its objective. Avoid repeating permanent repository instructions.
13. Leave changes unstaged and uncommitted unless explicitly authorised.
14. Never automatically start the next task. Stop for review after the recommendation.
15. When a task requires substantial additional context or tool activity, favour a clean handoff in `docs/PROJECT_STATUS.md`. Record the verified state, outstanding work and relevant evidence so the next developer can resume without a conversation recap.
