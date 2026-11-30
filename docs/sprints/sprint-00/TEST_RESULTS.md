# Batch A verification · 30 November 2026

Tested with Docker Compose v5.0.1 on Windows against the development example.

| Check | Result |
|---|---|
| `docker compose --env-file .env.example config --quiet` | PASS. Compose parsed and interpolated both services. |
| `docker compose --env-file .env.example config --format json` | PASS. PowerShell assertions found a loopback host binding and a health check for each service. |
| `git check-ignore .env` and `git check-ignore .env.example` | PASS. Exit codes 0 and 1 respectively confirm local settings are ignored and the example can be tracked. |
| `docker info --format '{{.ServerVersion}}'` | BLOCKED. Docker Desktop Linux engine pipe unavailable. Live startup, SQL and Redis PING remain unverified. |

Application tests executed: 0. The starting repository contained no application test suite. Reference accuracy and migration acceptance are pending.

## Master prompt batch · 30 November 2026

- Windows, Node v24.21.0, npm 11.19.0, Docker Compose v5.0.1. Ran `node scripts/setup/local.mjs` in an isolated working copy. Three cases passed. First run matched the example bytes, rerun preserved modified settings, and an invalid configuration returned a nonzero exit code.
- Checked the existing module map (35 rows) and both the revised board and matrix (12 task rows each). All three inventory checks passed.
- Ran `docker compose --env-file .env.example up -d --wait postgres redis` in the actual checkout. Both services reported healthy.
- Ran `docker compose --env-file .env.example exec -T postgres psql -U astro_dev -d astro_dev -Atc "SELECT 1"` and received 1. Ran `docker compose --env-file .env.example exec -T redis redis-cli ping` and received PONG. Both exited 0.
- No backend, frontend or migration tests were available. An early Python setup prototype could not run because the local Python installation lacked its encodings module. The delivered setup uses the existing Node runtime and no third-party packages.
