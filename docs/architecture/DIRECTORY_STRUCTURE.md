# ASTRO — Production Repository Directory Blueprint

**Delivery baseline v1.3 — 2 December 2026.** One complete public launch of all 35 modules (M01–M35), including all specified advanced features, on web/PWA, Android and iPhone/iOS. Mobile uses React Native + Expo + TypeScript; web uses React/Next.js; backend uses Python/FastAPI. Internal milestones organize development only. Research-marked details require approved specifications and validation before launch. A separate macOS desktop app is not included.

**Status:** Proposed implementation structure for a **monorepo + FastAPI modular monolith**, aligned with Project Plan v1.3 (2 Dec 2026). Folder placement is an engineering recommendation, **not a claim the folders already exist**. Create incrementally during Sprint 0 and subsequent internal milestones. Preserve repository files when integrating.

## 1. Repository topology

```text
astro/                               # Existing Git repository root; do not nest another astro/
├── AGENTS.md                        # Codex rules and safeguards
├── README.md                        # Setup, architecture links, commands
├── CONTRIBUTING.md                  # Development, code review, branching
├── SECURITY.md                      # Reporting and security practices
├── CHANGELOG.md
├── .editorconfig
├── .gitattributes
├── .gitignore
├── .env.example                     # Placeholder values only
├── docker-compose.yml               # Local-only dependencies/services
├── Makefile                         # Optional; provide PowerShell equivalents
├── .github/
│   ├── workflows/
│   │   ├── backend-ci.yml
│   │   ├── web-ci.yml
│   │   └── security.yml
│   └── pull_request_template.md
│
├── apps/
│   ├── backend/
│   │   ├── pyproject.toml
│   │   ├── Dockerfile
│   │   ├── alembic.ini
│   │   ├── migrations/
│   │   │   ├── env.py
│   │   │   └── versions/
│   │   ├── app/
│   │   │   ├── __init__.py
│   │   │   ├── main.py
│   │   │   ├── api/
│   │   │   │   ├── dependencies.py
│   │   │   │   └── v1/
│   │   │   │       └── router.py
│   │   │   ├── core/
│   │   │   │   ├── config.py
│   │   │   │   ├── logging.py
│   │   │   │   ├── exceptions.py
│   │   │   │   └── security.py
│   │   │   ├── db/
│   │   │   │   ├── base.py
│   │   │   │   └── session.py
│   │   │   ├── integrations/
│   │   │   │   ├── ephemeris/         # Adapter contract; provider choice pending
│   │   │   │   ├── storage/           # S3-compatible storage later
│   │   │   │   └── messaging/         # Email/SMS/push later
│   │   │   ├── shared/                # Shared backend concerns only
│   │   │   └── modules/               # Bounded business modules, see mapping
│   │   │       ├── auth/
│   │   │       ├── profiles/
│   │   │       ├── astronomy/
│   │   │       ├── planetary_positions/
│   │   │       ├── dasha/
│   │   │       ├── raasi_nakshatra/
│   │   │       ├── birth_charts/
│   │   │       ├── recommendations/
│   │   │       ├── prayers/
│   │   │       ├── provenance/
│   │   │       ├── content_review/
│   │   │       ├── localization/
│   │   │       ├── audio/
│   │   │       ├── dashboard/
│   │   │       ├── reminders/
│   │   │       ├── bookmarks/
│   │   │       ├── parihara/
│   │   │       ├── panchang/
│   │   │       ├── festivals/
│   │   │       ├── search/
│   │   │       ├── subscriptions/
│   │   │       ├── entitlements/
│   │   │       ├── admin/
│   │   │       ├── audit/
│   │   │       ├── privacy/
│   │   │       ├── support/
│   │   │       ├── settings/
│   │   │       └── analytics/
│   │   └── tests/
│   │       ├── unit/
│   │       ├── integration/
│   │       ├── golden/
│   │       └── security/
│   │
│   ├── web/
│   │   ├── package.json
│   │   ├── tsconfig.json
│   │   ├── next.config.ts
│   │   ├── Dockerfile
│   │   ├── public/
│   │   │   ├── icons/
│   │   │   └── fonts/                 # Approved bundled fonts when needed
│   │   ├── src/
│   │   │   ├── app/                    # Next.js App Router routes/layouts
│   │   │   ├── components/
│   │   │   │   ├── ui/
│   │   │   │   └── layout/
│   │   │   ├── features/               # Mirror feature group names as shipped
│   │   │   ├── services/               # HTTP client, API request wrappers
│   │   │   ├── lib/
│   │   │   ├── hooks/
│   │   │   ├── i18n/                   # Reviewed interface strings for all launch languages
│   │   │   ├── styles/
│   │   │   └── types/
│   │   └── tests/
│   │       ├── unit/
│   │       └── accessibility/
│   └── mobile/
│       ├── package.json                # React Native + Expo + TypeScript
│       ├── app.json                    # App configuration; no secrets
│       ├── src/                        # Mobile screens, features, services, i18n
│       └── tests/                      # Mobile behavior and accessibility
│
├── packages/
│   ├── api-contracts/                 # OpenAPI artifacts or generated client later
│   ├── shared-types/                  # TypeScript-only shared client contracts
│   └── design-tokens/                 # UI design tokens, not domain logic
│
├── data/
│   ├── reference/
│   │   ├── raasi/
│   │   ├── nakshatra/
│   │   ├── dasha/
│   │   ├── planetary/
│   │   └── panchang/
│   ├── golden-tests/                  # Reference fixtures + provenance/status
│   └── fixtures/                      # Synthetic, non-personal test fixtures
│
├── content/
│   ├── source-catalog/                # Metadata, not copyrighted source PDFs
│   ├── extraction/                    # Controlled workflow docs/templates only
│   ├── review-templates/
│   └── approved-manifests/            # Verifiable hashes/metadata, no invented text
│
├── infrastructure/
│   ├── docker/
│   ├── environments/
│   │   ├── development/
│   │   ├── staging/
│   │   └── production/
│   ├── monitoring/
│   └── deployment/
│
├── docs/
│   ├── PROJECT_STATUS.md
│   ├── project/
│   │   ├── Devotional_Companion_App_Final_Project_Plan.md # Current v1.3 specification
│   │   └── ASTRO_Corrected_Project_Understanding_Report.md # Corrected report, secondary
│   ├── architecture/
│   │   ├── DIRECTORY_STRUCTURE.md
│   │   └── ARCHITECTURE.md
│   ├── requirements/
│   │   └── TRACEABILITY_MATRIX.md
│   ├── decisions/
│   │   ├── DECISION_REGISTER.md
│   │   └── ADR-0001-foundation.md
│   ├── calculations/
│   ├── api/
│   ├── database/
│   ├── content/
│   ├── security/
│   ├── testing/
│   ├── runbooks/
│   └── sprints/
│       └── sprint-00/
│           ├── SPRINT_0_PROMPT.md
│           ├── TASKS.md
│           ├── BLOCKERS.md
│           ├── TEST_RESULTS.md
│           └── COMPLETION_REPORT.md
│
├── scripts/
│   ├── setup/
│   ├── database/
│   ├── validation/
│   └── development/
└── tests/
    ├── e2e/
    ├── performance/
    └── acceptance/
```

**Location of the three handoff files:** put `AGENTS.md` in the repository root; put this document at `docs/architecture/DIRECTORY_STRUCTURE.md`; put the sprint prompt at `docs/sprints/sprint-00/SPRINT_0_PROMPT.md`. Do not also maintain duplicate authoritative copies at root.

## 2. Bounded backend module convention

Example **when** a module needs an API and persistence:

```text
modules/<module_name>/
├── __init__.py
├── router.py        # HTTP transport and request/response mapping only
├── schemas.py       # Boundary/DTO validation
├── service.py       # Use-case orchestration
├── repository.py    # Persistence interface/implementation
├── models.py        # ORM persistence models
├── errors.py
└── domain/           # Pure business values and functions
```

This is a guideline rather than mandatory empty files. Modules consisting only of pure math may initially need **only `domain/` and tests**. Import direction: `router → service → domain/interfaces`; adapters implement interfaces. The domain must not import FastAPI, an ORM, Redis, network APIs or UI modules. Preserve transactional boundaries and avoid circular module dependencies; cross-module communication uses explicit interfaces/services.

## 3. Mapping of **all 35 plan modules**

The following maps original module identity to its intended code/document home. All modules are required for the complete launch. Cross-cutting modules need not have their own backend package.

| ID | Plan module | Delivery | Primary implementation home |
|---|---|---|---|
| M01 | Authentication and Account | Required at launch | `apps/backend/app/modules/auth/`; `apps/web/src/features/auth/` |
| M02 | User Profile and Birth Details | Required at launch | `.../modules/profiles/`; web `features/profile/` |
| M03 | Astronomy and Calculation Engine | Required at launch | `.../modules/astronomy/domain/`; `.../integrations/ephemeris/` |
| M04 | Planetary Positions Viewer | Required at launch | `.../modules/planetary_positions/`; web `features/planetary-positions/` |
| M05 | Vimshottari Dasha | Required at launch | `.../modules/dasha/domain/`; web `features/dasha/` later |
| M06 | Raasi and Nakshatra Calculator | Required at launch | `.../modules/raasi_nakshatra/domain/`; web `features/raasi-nakshatra/` later |
| M07 | Birth Chart and Divisional Charts | Required at launch | `.../modules/birth_charts/`; web `features/charts/` |
| M08 | Prayer Recommendation Engine | Required at launch | `.../modules/recommendations/` |
| M09 | Prayer Library and Canonical Text | Required at launch | `.../modules/prayers/`; web `features/prayers/` |
| M10 | Source and Provenance Management | Required at launch | `.../modules/provenance/`; `content/source-catalog/` |
| M11 | Review and Approval Workflow | Required at launch | `.../modules/content_review/`; `content/review-templates/` |
| M12 | Language, Transliteration, Translation | Required at launch | `.../modules/localization/`; web `i18n/` |
| M13 | Audio Recitation | Required at launch | `.../modules/audio/`; S3 adapter later |
| M14 | Home Dashboard | Required at launch | `.../modules/dashboard/`; web `features/dashboard/` |
| M15 | Reminders and Notifications | Required at launch | `.../modules/reminders/`; `.../integrations/messaging/` |
| M16 | Bookmarks and Reading Progress | Required at launch | `.../modules/bookmarks/`; web `features/bookmarks/` |
| M17 | Parihara | Required at launch | `.../modules/parihara/` |
| M18 | Panchang and Muhurta Display | Required at launch | `.../modules/panchang/`; web `features/panchang/` |
| M19 | Festival and Vrata Calendar | Required at launch | `.../modules/festivals/` |
| M20 | Search | Required at launch | `.../modules/search/`; web `features/search/` |
| M21 | Subscriptions and Payments | Required at launch | `.../modules/subscriptions/`; gateway adapter later |
| M22 | Entitlements | Required at launch | `.../modules/entitlements/` |
| M23 | Admin Dashboard | Required at launch | `.../modules/admin/`; web `features/admin/` |
| M24 | Audit Logs | Required at launch | `.../modules/audit/`; shared audit writer |
| M25 | Privacy, Consent and Data Rights | Required at launch | `.../modules/privacy/`; `docs/security/` |
| M26 | Security | Required at launch | `.../core/security.py`; middleware; CI scans; `docs/security/` |
| M27 | Support and Help Desk | Required at launch | `.../modules/support/` |
| M28 | Settings and Preferences | Required at launch | `.../modules/settings/`; web `features/settings/` |
| M29 | Analytics and Monitoring | Required at launch | `.../modules/analytics/`; `infrastructure/monitoring/` |
| M30 | Testing and Validation | Required at launch | `apps/backend/tests/`, `apps/web/tests/`, root `tests/`, `data/golden-tests/` |
| M31 | Infrastructure, DevOps and Release | Required at launch | `.github/workflows/`, `infrastructure/`, `scripts/` |
| M32 | Accessibility, Responsiveness, Localisation | Required at launch | web `components/`, `styles/`, `i18n/`, accessibility tests |
| M33 | Non-Functional Requirements | Required at launch | `docs/requirements/`, `tests/performance/`, monitoring configuration |
| M34 | Notification Templates | Required at launch | `.../integrations/messaging/`; versioned approved templates |
| M35 | Legal and Compliance Pages | Required at launch | web `app/` legal routes + `docs/security/` for counsel-reviewed source; no invented legal approval |

The literal `.../modules/` in table rows abbreviates `apps/backend/app/modules/`. Do not make a filesystem folder literally named `...`.

## 4. Sprint 0: what to create now vs leave planned

### Create now (subject to actual repository inspection)

- `AGENTS.md`, core README, `.gitignore`, `.env.example`, editor settings, initial CI.
- Backend startup, core configuration, health/readiness endpoints, database and Redis connectivity, migration infrastructure and **pure** `astronomy`, `raasi_nakshatra`, `dasha` mathematical domains/tests.
- Minimal Next.js application shell and foundational accessibility/localisation configuration, no feature screens.
- `data/golden-tests/` manifest with fixture provenance and status; exact independent tests, synthetic tests explicitly named.
- `content/source-catalog/` and `content/review-templates/` **metadata/templates only**.
- Architecture, Sprint 0 status/decision/blocker/test evidence documents.

### Leave as directory blueprint or documentation until authorised

Full auth/profile APIs, real birth-data persistence, recommendations UI and rules, prayer publishing, admin workflow implementation, notifications, planetary viewer, Dasha viewer, Panchang, payments, entitlements, charts, mobile-native, parihara, festivals, audio and advanced analytics. Avoid creating 35 empty packages just to satisfy a tree.

## 5. Source data, fixtures and licences

- **`data/reference/`:** language-reviewed reference mappings; each record can carry `source`, `source_version`, `review_status` and `verified_by`. No unsourced claims that Sanskrit/Tamil naming is approved.
- **`data/golden-tests/`:** include `case_id`, input provenance, exact known inputs, conventions, expected outputs, tolerance, verification status, reviewer/source and `BLOCKED` rationale where needed. Reference test TC-REF-01 cannot be fully active until unknown birth inputs are reconstructed and confirmed. Twenty reference profiles are a worklist, not auto-generated evidence.
- **`data/fixtures/`:** synthetic, deterministic, non-personal values only; do not present synthetic fixtures as a trusted Kundli or Panchang.
- **`content/`:** no publicly available copyrighted scans or source PDFs; authoritative books supplied later should remain in access-controlled storage unless rights explicitly permit inclusion. Never fill manifests with AI-generated canonical text, faux approvals or invented rights.
- **`packages/`:** do not duplicate backend astronomy formulas in TypeScript; expose computed results through versioned APIs/contracts.

## 6. Operational/environment separation

| Concern | Development | Staging | Production |
|---|---|---|---|
| Secrets | `.env` ignored; fake defaults only in examples | Secret manager | Secret manager |
| Database | Local PostgreSQL | Isolated DB + test data | Access-controlled DB, residency decision D-15 |
| Redis | Local service | Dedicated staging service | Managed or isolated service |
| Data | Synthetic fixtures | Non-personal test data | Real data only with privacy controls |
| Deploy | Compose/local commands | Later CI deployment after approval | Not configured during Sprint 0 |
| Backups | Restore plan rehearsals if possible | Verify recovery plan | Plan M31 daily full/hourly incremental; quarterly restore; RTO/RPO sign-off |

No production cloud configuration or deployment without explicit provider/residency and legal approvals. The original plan's RTO 4h/RPO 1h are **examples to confirm**, not unconditionally accepted service levels.

## 7. Developer operating rules

1. Inspect the real Git repository first and adapt to existing conventions; do not overwrite current work.
2. Maintain source-of-truth links to the original plan FR/BR/AC IDs and ADRs.
3. Create folders only when needed for the current batch; include `.gitkeep` only where a genuinely necessary empty directory must be tracked.
4. Test migrations, dependency locking and startup paths on the available environment; provide PowerShell equivalents for Windows if shell scripts are not portable.
5. Keep domain libraries independent from transport/storage providers and keep tests deterministic.
6. Do not mark a file, test or module complete without confirming its existence and actual evidence.
7. Update `docs/PROJECT_STATUS.md` and Sprint 0 logs after each development batch.

**This directory document specifies the intended shape of the repository; it does not authorise development beyond the current sprint.**
