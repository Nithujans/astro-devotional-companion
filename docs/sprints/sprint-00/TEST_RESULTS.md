# Batch A verification · 30 November 2026

Tested with Docker Compose v5.0.1 on Windows against the development example.

| Check | Result |
|---|---|
| `docker compose --env-file .env.example config --quiet` | PASS. Compose parsed and interpolated both services. |
| `docker compose --env-file .env.example config --format json` | PASS. PowerShell assertions found a loopback host binding and a health check for each service. |
| `git check-ignore .env` and `git check-ignore .env.example` | PASS. Exit codes 0 and 1 respectively confirm local settings are ignored and the example can be tracked. |
| `docker info --format '{{.ServerVersion}}'` | BLOCKED. Docker Desktop Linux engine pipe unavailable. Live startup, SQL and Redis PING remain unverified. |

Application tests executed: 0. The starting repository contained no application test suite. Reference accuracy and migration acceptance are pending.
