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

## S0-03 increment 1 · 30 November 2026

Baseline main at ab8b12f was clean. Verified plan §3.3, M26 and M31. Docker Desktop was offline initially and started with `docker desktop start --detach`. All Compose commands below used `docker compose --env-file .env.example` in the repository root.

| Command or check | Observed result |
|---|---|
| Compose `up -d --wait postgres redis`, PostgreSQL `SELECT 1`, Redis `PING` | Both containers healthy, SQL returned 1, Redis returned PONG. |
| `uv lock` inside the pinned image | Resolved 28 project and dependency entries. Locked installation succeeded with uv 0.9.30 and CPython 3.12.12. |
| Compose `up --build -d --wait backend` | Built image and passed container liveness check. |
| `docker build --target tests -t astro-backend-s003-tests apps/backend` then `docker run --rm --network none astro-backend-s003-tests` | Pytest 9 passed, 0 failed, 0 skipped, 0 blocked; 1 upstream HTTPX test-client deprecation warning. Injected async probes tested independent liveness, readiness combinations, error redaction, cancellation and recovery. |
| `curl.exe --noproxy '*' --max-time 4` against both health routes; Compose `pause` and `unpause` for each dependency and both together | Results below. Each dependency was restored in a finally block. |
| `docker inspect` before and after failure sequence | Backend container ID checked by the same inspection handle; start timestamp unchanged during the sequence, restart count 0. |
| Compose `logs --no-color backend` | Failure records contained the event and dependency label. No example password, PostgreSQL/Redis URI or traceback matched the check. |

| Live scenario | Liveness | Readiness | PostgreSQL / Redis | Readiness time |
|---|---|---|---|---|
| Healthy | 200 | 200 | up / up | 48 ms |
| PostgreSQL paused | 200 | 503 | down / up | 2.007 s |
| Redis paused | 200 | 503 | up / down | 2.008 s |
| Both paused | 200 | 503 | down / down | 2.008 s |
| After each restoration | — | 200 on all three requests | up / up | 21–23 ms |

All three services subsequently reported healthy and a final HTTP request returned ready. A later inspection showed a different backend start timestamp after the outage sequence; its cause was not established. Recovery to HTTP 200 was verified before that change.

Installed runtime dependencies include FastAPI 0.165.0, Uvicorn 0.55.0, Pydantic Settings 2.16.3, asyncpg 0.32.0 and redis 8.2.0. Test dependencies include pytest 9.2.0 and HTTPX 0.29.0. See apps/backend/uv.lock for the complete resolution and hashes.

Created under apps/backend: .dockerignore, Dockerfile, pyproject.toml, uv.lock, app/config.py, app/main.py, app/probes.py and tests/test_health.py. Updated docker-compose.yml, .env.example, README.md, project status, ADR-0001, traceability matrix, sprint board, blockers and this evidence record.

## S0-03 increment 2 · 30 November 2026

- Baseline main at 013ce60. Existing root AGENTS, status and board edits were present. The earlier test image passed 9 tests and emitted the Starlette 1.10.0 warning on the HTTPX 0.29.0 fallback. Inspection of the installed Starlette client confirmed it prefers HTTPX2.
- Ran uv lock against the digest-pinned backend toolchain. Runtime versions remained FastAPI 0.165.0, Starlette 1.10.0 and Pydantic 2.14.4. Dev HTTPX2 resolved to 2.17.0.
- Built the tests target and ran docker run --rm --network none astro-s003-i2-tests. Final result: 32 passed in 4.06s, 0 failed, 0 skipped, 0 blocked; no warnings reported. All 9 existing health tests and 23 new cases passed. The new cases include 12 overlapping requests and request-context cleanup, supplied and unsafe correlation headers, malformed and invalid bodies, redaction, safe 405 headers, unexpected failures and subsequent healthy requests.
- An isolated Uvicorn server on an ephemeral loopback port returned 400 (malformed JSON), 422 (schema), 500 (unexpected exception) and then 200 (liveness). Test routes exist only in the tests.
- The first standalone offline lock check lacked a writable cache for the non-root user. Retried with docker run --rm --network none -e UV_CACHE_DIR=/tmp/uv-cache astro-s003-i2-tests uv lock --check --offline. Passed; 29 resolved entries.
- Ran docker compose --env-file .env.example up -d --build --wait. All three containers reported healthy. Loopback HTTP checks with Invoke-WebRequest returned GET /api/v1/health/live 200, GET /api/v1/health/ready 200 (both dependencies up), GET /unknown 404 and POST /api/v1/health/live 405 (Allow includes GET). Each carried a server UUID; both errors matched their header IDs. Compose log checks found the correlated 404/405 events and no synthetic query marker or traceback.
- Dependency outages and bounded timeout were exercised by the regression suite. Physical service interruptions were last exercised in Increment 1. No backend lint or type-check command is configured.

## 1 December 2026 · S0-03 Increment 3

Clean main baseline 88d7291. Reflog and commit history show successive foundation, workflow and Increment 2 commits. Prior tests and workflow rule were present. No history repair was necessary.

- docker build -q --target tests -t astro-s003-i3-tests apps/backend and docker run --rm --network none astro-s003-i3-tests: 61 passed in 5.53 seconds, including 32 existing and 29 new cases; 0 failed, skipped or blocked. Verified allowed/denied origins, invalid configuration, preflight methods and headers, absent credential permission, API security headers and matching request IDs across 200/400/404/405/422/500/503. Checked the three documentation HTML routes and CSP headers; browser rendering was not tested.
- docker run --rm --network none -e UV_CACHE_DIR=/tmp/uv-cache astro-s003-i3-tests uv lock --check --offline: passed, 29 resolved entries. The dependency files are unchanged.
- docker compose --env-file .env.example config --quiet: passed. With the localhost:3000 test origin set in the shell, docker compose --env-file .env.example up --build -d --wait: backend, Redis and PostgreSQL healthy.
- PowerShell Invoke-WebRequest against loopback: allowed readiness GET returned 200 and both dependencies up; unlisted liveness GET returned 200 without origin permission. OPTIONS returned 200 for allowed GET/Content-Type and 400 for an unlisted origin, DELETE, or Authorization. An unknown path returned 404; unsupported POST returned 405. Checked the four security headers, request IDs, sanitized error correlation, absence of credential permission and absence of HSTS.
- Restored the empty example allowlist using docker compose --env-file .env.example up -d --wait backend. Readiness returned 200 without origin permission; the previously permitted preflight returned 400.
- No regression observed in the executed suite or HTTP samples. TLS/HSTS deployment validation remains pending. The historical start-timestamp investigation remains open; the two backend recreations in this run were requested Compose configuration changes.
