# Astro — Devotional Companion

Astro is a devotional companion for web and mobile. It brings together source-verified devotional reading, Panchang, and clearly explained astrology calculations.

## Project documents

- [Final Project Plan v1.3](docs/project/Devotional_Companion_App_Final_Project_Plan.md)
- [Detailed Software Requirements Specification v1.1](docs/Devotional_Companion_App_Detailed_SRS.md)
- [Complete Project Workflow v3](docs/Astro_Complete_Project_Workflow_v3.pdf)

## Development starting point

Start with Sprint 0 in the project plan and workflow. One public launch covers M01–M35 and all specified capabilities on web/PWA, Android and iOS together. Internal milestones sequence implementation only. Web uses React/Next.js, mobile uses React Native + Expo + TypeScript, and the backend uses Python/FastAPI. Establish the shared foundation, confirm calculation conventions and licensing, and establish reference fixtures and the content-review process before feature development.

## Local development

From the repository root with Docker Compose v2 or later and a running Linux container engine, create a local configuration on first use. In PowerShell run `if (!(Test-Path .env)) { Copy-Item .env.example .env }`. In a POSIX shell use `test -e .env || cp .env.example .env`. Adjust local ports in .env if needed.

```sh
docker compose config --quiet
docker compose up -d --wait
docker compose exec postgres psql -U astro_dev -d astro_dev -c "select 1"
docker compose exec redis redis-cli ping
docker compose stop
```

The SQL command uses the example database and user. A healthy local stack returns one SQL row and Redis PONG. Follow [Sprint 0 status](docs/PROJECT_STATUS.md) for implementation and test evidence.

Run `node scripts/setup/local.mjs` from the repository root. It creates `.env` on first use, preserves existing settings and validates the Compose configuration. Follow the Compose commands above to start and test the services.

## Backend health checks

From the repository root run `docker compose --env-file .env.example up -d --build --wait` for the example stack, or omit `--env-file .env.example` to use your local .env. The backend is bound to 127.0.0.1:8000 by default (BACKEND_PORT).

GET /api/v1/health/live returns 200 while the API can serve requests. GET /api/v1/health/ready runs SELECT 1 and PING concurrently and returns 503 if either fails. Each probe has a two-second default budget, configurable via HEALTH_TIMEOUT_SECONDS (positive, maximum five seconds). Allow transport and scheduling overhead; the local HTTP smoke check uses a four-second client deadline at the default setting. The backend can start independently with `docker compose up -d --build backend`.

Run the isolated tests with `docker build --target tests -t astro-backend-s003-tests apps/backend` followed by `docker run --rm --network none astro-backend-s003-tests`.

## Web shell, migrations and quality checks

Open the [development web shell](http://127.0.0.1:3000) after starting Compose. The server renders English or Tamil interface copy and checks API readiness. See the [foundation test guide](docs/testing/SPRINT_0.md), [database design](docs/database/FOUNDATION.md) and [sprint review](docs/sprints/sprint-00/COMPLETION_REPORT.md).
