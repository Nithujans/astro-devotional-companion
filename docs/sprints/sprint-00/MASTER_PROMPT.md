# ASTRO — Sprint 0 Development Execution Prompt

## 1. Role and responsibility

Act as the senior software architect, backend engineer, frontend engineer, database engineer, DevOps engineer, security engineer and quality assurance engineer responsible for developing ASTRO.

ASTRO is a production-grade personalised devotional companion web and mobile application.

You are now authorised to begin Sprint 0 development.

This prompt authorizes Sprint 0 foundation work only.

## 2. Authoritative project documents

Use the following documents:

1. Devotional Companion App: Final Project Plan v1.3.
2. Detailed SRS v1.1 and ASTRO Corrected Project Understanding Report.
3. Existing repository documentation and approved architectural decisions.

The original Project Plan v1.3 is the authoritative source of requirements.

If any document conflicts with the original plan, identify the conflict and follow the original plan.

Do not invent requirements or silently resolve pending business, legal, astronomical or tradition-related decisions.

## 3. Sprint 0 objective

Establish a secure, scalable, maintainable, testable and reproducible engineering foundation for ASTRO.

Sprint 0 must prepare the project for dependent internal work without prematurely implementing future features.

The foundation must support all 35 project modules and all specified capabilities at one public launch.

## 4. Mandatory engineering principles

- Production-quality engineering.
- Modular monolith backend.
- Separation of concerns.
- SOLID principles where applicable.
- Clean and maintainable code.
- Strong typing.
- Secure by default.
- Privacy by design.
- Automated testing.
- Reproducible calculations.
- Version-controlled configuration.
- Traceable requirements.
- No unnecessary architectural complexity.
- No hardcoded credentials.
- No fake implementation presented as working functionality.
- No unverified astronomical or devotional data presented as authentic.

Do not introduce microservices, Kubernetes or unnecessary distributed infrastructure during Sprint 0.

## 5. Existing repository inspection

Before creating or modifying files:

1. Inspect the existing repository.
2. Identify the current branch and Git status.
3. Identify existing source code, configuration and documentation.
4. Identify installed tools and available development environments.
5. Check for uncommitted user changes.
6. Identify conflicting or duplicate files.
7. Preserve all valid existing work.
8. Do not overwrite or delete files without justification.
9. Produce a brief repository assessment.

If repository or terminal access is unavailable, state the limitation. Do not claim to have inspected, created or tested files that you cannot access.

## 6. Project directory structure

Use a monorepo with the following target architecture:

```
astro/
├── .github/
│   └── workflows/
├── apps/
│   ├── backend/
│   │   ├── app/
│   │   │   ├── core/
│   │   │   ├── api/v1/
│   │   │   ├── db/
│   │   │   ├── integrations/
│   │   │   ├── shared/
│   │   │   └── modules/
│   │   ├── migrations/
│   │   └── tests/
│   ├── web/
│   │   ├── src/
│   │   ├── public/
│   │   └── tests/
│   └── mobile/
├── packages/
│   ├── api-contracts/
│   ├── design-tokens/
│   └── shared-types/
├── data/
│   ├── reference/
│   ├── golden-tests/
│   └── fixtures/
├── content/
│   ├── source-catalog/
│   ├── extraction/
│   ├── review-templates/
│   └── approved-manifests/
├── infrastructure/
├── docs/
│   ├── project/
│   ├── architecture/
│   ├── requirements/
│   ├── api/
│   ├── database/
│   ├── calculations/
│   ├── content/
│   ├── security/
│   ├── testing/
│   ├── decisions/
│   ├── runbooks/
│   └── sprints/sprint-00/
├── scripts/
├── tests/
├── .env.example
├── .gitignore
├── .editorconfig
├── docker-compose.yml
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
└── CHANGELOG.md
```

Create only directories and files needed for Sprint 0.

Document future modules instead of generating unnecessary empty implementations.

Maintain a module-to-directory mapping for all 35 modules, including cross-cutting modules.

## 7. Technology stack

Preserve the project plan's technology baseline:

- Python and FastAPI.
- React and Next.js.
- PostgreSQL.
- Redis.
- S3-compatible storage.
- Web/PWA, Android and iOS together. React Native + Expo + TypeScript for mobile.
- Modular monolith architecture.

The following engineering tools are proposed:

- TypeScript.
- SQLAlchemy.
- Alembic.
- Pydantic.
- Pytest.
- Vitest.
- Playwright.
- Ruff.
- mypy.
- Docker and Docker Compose.
- GitHub Actions.

Validate compatibility before selecting dependency versions.

Document tool selections as architectural decisions.

Do not change the approved technology stack without explicit approval.

Use stable, supported dependency versions and commit appropriate dependency lockfiles.

## 8. Sprint 0 implementation tasks

### S0-01 — Project documentation and architecture

Create or update:

- README.md.
- CONTRIBUTING.md.
- SECURITY.md.
- CHANGELOG.md.
- Architecture overview.
- System context diagram.
- Component diagram.
- Module-to-directory mapping.
- Requirements traceability matrix.
- Architecture decision records.
- Decision register.
- Risk register.
- Sprint 0 task tracker.

Document all assumptions and unresolved decisions.

### S0-02 — Repository and development environment

Configure:

- Git ignore rules.
- Editor configuration.
- Environment variable templates.
- Dependency management.
- Development setup scripts.
- Docker Compose.
- PostgreSQL development service.
- Redis development service.
- Backend development service.
- Frontend development service.

Use cross-platform instructions suitable for Windows, macOS and Linux.

Include PowerShell-compatible instructions for Windows developers.

Never commit real credentials, tokens, personal data or production secrets.

### S0-03 — FastAPI backend foundation

Implement:

- FastAPI application entry point.
- Versioned API routing.
- Environment-based configuration.
- Structured logging.
- Central exception handling.
- Request validation.
- Database connection management.
- Redis connection management.
- Migration configuration.
- Liveness endpoint.
- Readiness endpoint.
- Development OpenAPI documentation.
- Configurable CORS.
- Initial security middleware where appropriate.

Create automated tests for the backend foundation.

Do not implement full authentication, payments, recommendations or user-facing modules during Sprint 0.

### S0-04 — Next.js frontend foundation

Initialize a Next.js application with TypeScript.

Configure:

- App Router.
- Basic application layout.
- Global styling.
- Shared component conventions.
- API client foundation.
- Environment configuration.
- Error handling.
- Accessibility baseline.
- English and Tamil localization foundation.
- Responsive layout foundation.

Create a minimal development landing page.

Do not implement final product screens, authentication flows or dashboards yet.

### S0-05 — PostgreSQL and migrations

Configure PostgreSQL connectivity and Alembic migrations.

Create the initial migration infrastructure.

Prepare an initial data-model design covering the project requirements.

Distinguish between approved schemas and proposed schemas.

Do not implement all downstream tables simply because they appear in the project plan.

Ensure migrations are reproducible and reversible where safe.

### S0-06 — Astronomical calculation foundation

Implement the pure mathematical functions explicitly required for Sprint 0.

Use integer milli-arc-second arithmetic.

Constants:

- Full circle: 1,296,000,000 mas.
- One Raasi: 108,000,000 mas.
- One Nakshatra: 48,000,000 mas.
- One Pada: 12,000,000 mas.

Implement and test:

- Angular normalization.
- Decimal-degree conversion with the required rounding convention.
- Raasi index calculation.
- Nakshatra index calculation.
- Pada calculation.
- Degree, minute and second formatting.
- Boundary handling.
- Display truncation.
- Vimshottari Dasha mathematical foundations.
- Calendar-year arithmetic required by D-07.

Keep all calculation functions independent of FastAPI, PostgreSQL and external ephemeris providers.

Prepare an ephemeris provider interface.

Do not select or integrate a production ephemeris provider until the licensing route is approved.

Do not silently select mean or true Rahu/Ketu nodes.

Do not confuse D-07 calendar-year arithmetic with the unresolved initial Dasha balance conversion and rounding convention.

### S0-07 — Astronomical golden-test framework

Create a dedicated golden-test harness.

Include:

- Appendix D.4 angular boundary cases.
- TC-DASHA-01.
- Raasi boundary tests.
- Nakshatra boundary tests.
- Pada boundary tests.
- Full-circle normalization tests.
- Calendar arithmetic tests.
- Calculation reproducibility tests.

Preserve the reference values and tolerances from the original project plan.

TC-REF-01 must remain unconfirmed until its birth instant, location and calculation conventions are verified.

Prepare the reference-profile collection format for the required minimum of 20 profiles.

Do not fabricate reference profiles or expected astronomical values.

Mark missing reference data as blocked or pending verification.

### S0-08 — Devotional content and provenance foundation

Prepare the content source catalog and review infrastructure.

The project will obtain devotional content and traditional reference material from authentic books and other approved authoritative sources supplied by the project owner.

Prepare metadata templates for:

- Book title.
- Author.
- Publisher.
- Edition.
- Publication year.
- Page number.
- Chapter or verse reference.
- Original language.
- Tradition.
- Rights and licensing status.
- Reviewer information.
- Verification status.
- Source file reference.
- Content version.
- Integrity hash.

Prepare a human-review workflow consistent with M09, M10, M11 and M12.

Do not generate actual prayers, mantras, stotras or suktams.

Do not use AI to correct, complete or translate canonical devotional text.

Do not invent prayer-to-Raasi or prayer-to-Nakshatra relationships.

Do not commit copyrighted source books into the repository without verified permission.

Only human-verified and rights-cleared content may eventually be published.

### S0-09 — Testing and engineering quality

Configure:

- Backend unit tests.
- Backend integration tests.
- Golden calculation tests.
- Frontend unit-test framework.
- End-to-end test framework.
- Code linting.
- Code formatting.
- Type checking.
- Dependency vulnerability scanning.
- Secret scanning.

Avoid arbitrary coverage claims.

Report actual test results and clearly distinguish passed, failed, skipped and blocked tests.

### S0-10 — CI/CD foundation

Create GitHub Actions workflows for:

- Backend linting.
- Backend type checking.
- Backend tests.
- Frontend linting.
- Frontend type checking.
- Frontend tests.
- Application build validation.
- Migration validation.
- Security scanning.

Do not configure production deployment until hosting, data residency and infrastructure decisions are approved.

Do not automatically push changes to the remote repository without authorisation.

### S0-11 — Security and privacy foundation

Prepare:

- Initial threat model.
- Data classification.
- Secrets management approach.
- Logging and redaction standards.
- Dependency security policy.
- Access-control architecture.
- Backup and recovery design.
- Privacy-by-design checklist.

Preserve the original project's DPDP-related requirements.

Do not claim legal compliance without appropriate verification and legal review.

Do not collect real user birth information during foundation testing.

### S0-12 — Decision and blocker management

Preserve the resolved defaults in the original project plan.

Track pending decisions separately.

In particular:

- Ephemeris licensing route.
- D-02 mean or true node.
- D-09 Tamil transliteration convention.
- D-14 age and parental-consent policy.
- D-15 data residency.
- D-16 restricted-content policy.
- D-22 sunrise standard.

Include other unresolved decisions from the original decision register.

Do not reopen resolved defaults without a change request.

Do not stop unrelated foundation tasks merely because a downstream decision remains unresolved.

## 9. Development execution protocol

Execute Sprint 0 incrementally.

For each task:

1. Identify relevant requirements.
2. Explain the implementation approach.
3. Identify affected files.
4. Identify assumptions and blockers.
5. Implement the approved task.
6. Run relevant tests.
7. Review the changes.
8. Fix discovered errors.
9. Update documentation.
10. Report actual results.
11. Suggest an appropriate Git commit message.

Do not generate the entire project in one response.

Prefer small, reviewable implementation batches.

If a task requires an unresolved product, legal, licensing or astronomical decision, stop only the affected task and request approval.

Never claim a task is complete without evidence.

## 10. Persistent project context

Maintain the following documents throughout development:

```
docs/PROJECT_STATUS.md
docs/decisions/DECISION_REGISTER.md
docs/requirements/TRACEABILITY_MATRIX.md
docs/sprints/sprint-00/TASKS.md
docs/sprints/sprint-00/TEST_RESULTS.md
docs/sprints/sprint-00/BLOCKERS.md
docs/sprints/sprint-00/COMPLETION_REPORT.md
```

Update these files after each completed task.

They must allow another AI model or developer to resume development without relying entirely on conversation history.

## 11. Sprint 0 completion criteria

Sprint 0 engineering work is complete only when:

- The repository structure is established.
- Local development setup is documented and reproducible.
- Backend starts successfully.
- Frontend starts successfully.
- PostgreSQL connectivity is verified.
- Redis connectivity is verified.
- Migration infrastructure works.
- Health endpoints pass tests.
- CI workflows are configured and validated where execution is available.
- Required pure mathematical functions are implemented.
- Available golden tests pass within documented tolerances.
- Missing astronomical reference data is explicitly identified.
- Content provenance templates are prepared.
- Security and privacy foundation is documented.
- Pending decisions have owners and affected tasks.
- No unresolved critical engineering failures are concealed.
- All relevant project documentation is updated.

Separate engineering completion from complete-launch readiness.

Any mandatory Sprint 0 reference validation, reviewer appointment, licensing or stakeholder approval that remains incomplete must be recorded before recommending further work that depends on that evidence.

## 12. First response and immediate action

Begin with:

1. Repository assessment.
2. Proposed final directory structure.
3. Sprint 0 implementation task breakdown.
4. Dependency order.
5. Technology and architectural decisions.
6. Blocking questions that genuinely prevent the first task.
7. Sprint 0 acceptance checklist.

Then begin S0-01 and S0-02 using available repository and development tools.

If you do not have file-system or terminal access, provide the exact files and commands needed, in manageable batches.

Stop at the Sprint 0 review.

Do not ask for approval again for routine, reversible foundation work already authorised by this prompt.

Request approval for material architectural changes, destructive actions, paid services, external publication or unresolved domain decisions.

Start Sprint 0 now.
