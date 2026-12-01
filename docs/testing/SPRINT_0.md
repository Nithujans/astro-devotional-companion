# Running the Sprint 0 evidence

From the root, run `node scripts/setup/local.mjs` and `docker compose up -d --build --wait`. The Next.js shell listens on 127.0.0.1:3000, FastAPI on 127.0.0.1:8000. In Compose the web server reads API_BASE_URL and calls backend:8000. The browser needs no CORS exception. Try /?lang=ta, /manifest.webmanifest, /openapi.json and /docs on their respective services. WEB_PORT, BACKEND_PORT, POSTGRES_PORT and REDIS_PORT can be overridden before startup.

Build the backend test image using `docker build --target tests -t astro-tests apps/backend`. Run `docker run --rm --network none astro-tests`. Run only the golden cases by appending `python -m pytest -p no:cacheprovider tests/golden`. The machine-readable fixture is kept alongside the harness and listed in data/golden-tests/manifest.json. The reference profile template tracks private evidence and remains blank until verified.

From apps/web with Node 24, run `npm ci`, `npm run lint`, `npm run format:check`, `npm run typecheck` and `npm test`. With the stack running, use `npx playwright install chromium` followed by `npm run test:e2e`. To use installed Edge on Windows, set `$env:PLAYWRIGHT_CHANNEL='msedge'` in PowerShell. WEB_BASE_URL overrides the default test URL.

See .github/workflows/foundation.yml for exact backend lint/type/format, offline lock, dependency audit, migration, build and secret-scan commands. Run downgrade checks only on a disposable database. CI has no deployment step. Stop local services with `docker compose stop`; volumes persist.
