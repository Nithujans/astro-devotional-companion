# Sprint 0 board

The [master prompt](MASTER_PROMPT.md) supplies the current task IDs. The v1.2 plan governs product requirements. Earlier records used S0-07 for the ephemeris contract (now 06), S0-08 for reference tests (now 07), S0-09 for content (now 08), S0-10 for quality and CI (now 09/10) and S0-11 for sprint review (now the completion report).

| ID | Deliverable | Status | Acceptance evidence |
|---|---|---|---|
| S0-01 | Project documentation and architecture | DONE | Repository guides, diagrams, module map, risks and ADR-0001 |
| S0-02 | Development environment | IN_PROGRESS | PostgreSQL, Redis and locked backend verified; frontend service pending |
| S0-03 | Backend foundation | IN_PROGRESS | Increments 1–3 verified. Foundation acceptance review and S0-05 integration pending. |
| S0-04 | Web foundation | NOT_STARTED | Build accessible Next.js shell and test locale selection and error handling |
| S0-05 | Persistence and migrations | NOT_STARTED | Test upgrade and downgrade; distinguish proposed and implemented schema |
| S0-06 | Pure calculation domain and ephemeris contract | NOT_STARTED | Exercise integer operations and duration mathematics independently of providers |
| S0-07 | Golden test harness and reference collection | NOT_STARTED | Exercise boundaries and known TC-DASHA-01 inputs; track 20 trusted profiles |
| S0-08 | Content provenance and review | IN_PROGRESS | Intake checklist exists; version, integrity and reviewer templates pending |
| S0-09 | Testing and engineering quality | NOT_STARTED | Run unit, integration, golden and E2E suites, lint, types and security scans |
| S0-10 | CI workflows | NOT_STARTED | Validate backend, web, migration and scanning jobs |
| S0-11 | Security and privacy | NOT_STARTED | Document and review threats, data classes, access, recovery and log controls |
| S0-12 | Decisions and blockers | IN_PROGRESS | Decision register exists; reference, licensing and owner approvals outstanding |

Start with 01/02, then develop 03/04/05. Pair 06 with 07. Run 08 and 12 alongside engineering. Introduce 09/11 controls with each implementation and automate them in 10. Review the checklist in [the completion report](COMPLETION_REPORT.md) before requesting approval.

### S0-03 · Increment 2 · DONE

Shared validation, JSON and HTTP exception handling, request IDs and correlated diagnostics verified. All 32 tests passed, including all nine health regressions. The root AGENTS.md governs the handoff after each increment.

### S0-03 · Increment 3 · DONE

Explicit-origin CORS and response headers verified by the full 61-test suite and live Compose HTTP checks.

### S0-03 · Increment 4 · NOT_STARTED

Proposed for review: reconcile backend acceptance against the master prompt, smoke-test development OpenAPI and record remaining persistence/migration dependencies under S0-05. Keep approval and live-service evidence separate.
