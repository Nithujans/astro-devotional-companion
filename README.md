# Astro — Devotional Companion

Astro is a devotional companion for web and mobile. It brings together source-verified devotional reading, Panchang, and clearly explained astrology calculations.

## Project documents

- [Final Project Plan v1.2](docs/project/Devotional_Companion_App_Final_Project_Plan.md)
- [Detailed Software Requirements Specification](docs/Devotional_Companion_App_Detailed_SRS.md)
- [Complete Project Workflow v3](docs/Astro_Complete_Project_Workflow_v3.pdf)

## Development starting point

Start with Sprint 0 in the project plan and workflow. Set up the web-first foundation, confirm calculation conventions and licensing, and establish reference fixtures and the content-review process before feature development.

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
