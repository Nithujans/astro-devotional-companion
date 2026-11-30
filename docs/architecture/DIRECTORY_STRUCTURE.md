# ASTRO — Production Repository Directory Blueprint

**Status:** Proposed implementation structure for a **monorepo + FastAPI modular monolith**, aligned with Project Plan v1.2 (29 Nov 2026). Folder placement is an engineering recommendation, **not a claim the folders already exist**. Create incrementally during Sprint 0 and later phases. Preserve repository files when integrating.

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
│   │   │   ├── i18n/                   # English/Tamil reviewed interface strings
│   │   │   ├── styles/
│   │   │   └── types/
│   │   └── tests/
│   │       ├── unit/
│   │       └── accessibility/
│   └── mobile/
│       └── README.md                   # Placeholder only; native Phase 2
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
│   │   ├── PROJECT_PLAN.md            # Original v1.2, unchanged
│   │   └── PROJECT_UNDERSTANDING.md   # Corrected report, secondary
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

The following maps original module identity to its intended code/document home. **Phase** is from the plan's Module Index, with explicitly noted partial phases. Cross-cutting modules need not have their own backend package.

| ID | Plan module | Phase | Primary implementation home |
|---|---|---|---|
| M01 | Authentication and Account | 1A | `apps/backend/app/modules/auth/`; `apps/web/src/features/auth/` |
| M02 | User Profile and Birth Details | 1A | `.../modules/profiles/`; web `features/profile/` |
| M03 | Astronomy and Calculation Engine | 1A; **pure core in Sprint 0** | `.../modules/astronomy/domain/`; `.../integrations/ephemeris/` |
| M04 | Planetary Positions Viewer | 1B | `.../modules/planetary_positions/`; web `features/planetary-positions/` |
| M05 | Vimshottari Dasha | 1B viewer; **pure math in Sprint 0**; Antardasha entitlement 1C | `.../modules/dasha/domain/`; web `features/dasha/` later |
| M06 | Raasi and Nakshatra Calculator | 1A; **pure core in Sprint 0** | `.../modules/raasi_nakshatra/domain/`; web `features/raasi-nakshatra/` later |
| M07 | Birth Chart and Divisional Charts | 2 | `.../modules/birth_charts/`; web `features/charts/` |
| M08 | Prayer Recommendation Engine | 1A | `.../modules/recommendations/` |
| M09 | Prayer Library and Canonical Text | 1A | `.../modules/prayers/`; web `features/prayers/` |
| M10 | Source and Provenance Management | 1A; **catalog templates Sprint 0** | `.../modules/provenance/`; `content/source-catalog/` |
| M11 | Review and Approval Workflow | 1A; **workflow design Sprint 0** | `.../modules/content_review/`; `content/review-templates/` |
| M12 | Language, Transliteration, Translation | 1A English/Tamil | `.../modules/localization/`; web `i18n/` |
| M13 | Audio Recitation | 3 | `.../modules/audio/`; S3 adapter later |
| M14 | Home Dashboard | 1A minimal; 1B full | `.../modules/dashboard/`; web `features/dashboard/` |
| M15 | Reminders and Notifications | 1A | `.../modules/reminders/`; `.../integrations/messaging/` |
| M16 | Bookmarks and Reading Progress | 1A | `.../modules/bookmarks/`; web `features/bookmarks/` |
| M17 | Parihara | 2 | `.../modules/parihara/` |
| M18 | Panchang and Muhurta Display | 1B one Drik convention | `.../modules/panchang/`; web `features/panchang/` |
| M19 | Festival and Vrata Calendar | 2 | `.../modules/festivals/` |
| M20 | Search | 1A | `.../modules/search/`; web `features/search/` |
| M21 | Subscriptions and Payments | 1C | `.../modules/subscriptions/`; gateway adapter later |
| M22 | Entitlements | 1C | `.../modules/entitlements/` |
| M23 | Admin Dashboard | 1A content; later additions per module | `.../modules/admin/`; web `features/admin/` |
| M24 | Audit Logs | 1A | `.../modules/audit/`; shared audit writer |
| M25 | Privacy, Consent and Data Rights | 1A | `.../modules/privacy/`; `docs/security/` |
| M26 | Security | 1A and ongoing | `.../core/security.py`; middleware; CI scans; `docs/security/` |
| M27 | Support and Help Desk | 1B | `.../modules/support/` |
| M28 | Settings and Preferences | 1A minimal, later expansion | `.../modules/settings/`; web `features/settings/` |
| M29 | Analytics and Monitoring | 1B; **error monitoring 1A** | `.../modules/analytics/`; `infrastructure/monitoring/` |
| M30 | Testing and Validation | 1A onward; **foundation Sprint 0** | `apps/backend/tests/`, `apps/web/tests/`, root `tests/`, `data/golden-tests/` |
| M31 | Infrastructure, DevOps and Release | 1A onward; **foundation Sprint 0** | `.github/workflows/`, `infrastructure/`, `scripts/` |
| M32 | Accessibility, Responsiveness, Localisation | 1A onward; **baseline Sprint 0** | web `components/`, `styles/`, `i18n/`, accessibility tests |
| M33 | Non-Functional Requirements | all | `docs/requirements/`, `tests/performance/`, monitoring configuration |
| M34 | Notification Templates | 1A | `.../integrations/messaging/`; versioned approved templates |
| M35 | Legal and Compliance Pages | 1A | web `app/` legal routes + `docs/security/` for counsel-reviewed source; no invented legal approval |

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
