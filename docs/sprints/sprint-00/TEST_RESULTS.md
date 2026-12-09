# Batch A verification · 30 November 2026

**Current public-case checkpoint, 5 December 2026.** Ran curl.exe --proto =https --fail --silent --show-error --connect-timeout 10 --max-time 65 URL against each of four manifest URLs. All returned exit 0 on attempt one. Used Python hashlib, zipfile and struct in memory to inspect sizes, digests, notice files and SPK summary descriptors. Checked IERS epoch rows and bulletin text. No artifact was installed or retained. All four outstanding files were retrieved on 5 December 2026. NumPy 2.3.5 matches PyPI SHA-256. DE440s matches NAIF MD5; its SHA-256 is local. Both time-table SHA-256 values are local only. The Moon (301) and Earth (399) type-2 J2000 segments relative to barycentre 3 cover 2025-01-01. UT1 records for MJD 60676 and 60677 and the effective leap offset of 37 seconds cover the proposed instant. The inertial geocentric case uses no rotating surface observer.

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

## Sprint 0 board verification · 1 December 2026

- Backend acceptance: GET /openapi.json returned OpenAPI 3.1.0 with both health GET operations, including readiness 503. /docs, /redoc and /api/v1/health/ready returned 200. Headless Edge rendered two actual Swagger operations. Earlier increments contain outage, exception, CORS and redaction results.
- Built the backend tests target and ran docker run --rm --network none astro-s0-quality. The suite includes the prior 61 tests and four pure/golden tests. Coverage includes every Pada boundary ±1 mas (also all sign/star boundaries), wrap, truncated display, explicit half-up conversion, invalid inputs, exact fractional balance and period arithmetic. TC-DASHA-01 uses its given first END date; independent chart accuracy remains blocked.
- Ruff lint/format and mypy cover app, migrations and tests as configured; mypy covers 11 app/migration files. Offline uv lock check resolved 65 entries. pip-audit --local reported no known vulnerabilities in the test environment. No coverage percentage claimed.
- npm ci built Next.js 16.4.6 on Node 24. npm run lint, typecheck, format:check, npm test passed (2 unit tests), and npm audit --audit-level=high found 0 vulnerabilities. Resolved initial Next link lint and tool peer incompatibility using Next Link, ESLint 10 and compatible TypeScript/Next plugins.
- Ran docker compose --env-file .env.example -p astro-s0-verify up --build -d --wait with isolated loopback ports. Four services healthy. On that verification database ran alembic upgrade head, current --check-heads, downgrade base, upgrade head and current --check-heads. Direct SQL confirmed 0001_baseline, an empty revision table after downgrade, then 0001_baseline restored. No user database downgrade.
- Manifest and both PNG icon endpoints returned 200. WEB_BASE_URL=http://127.0.0.1:3307 PLAYWRIGHT_CHANNEL=msedge npm run test:e2e passed (1 browser test, 360px layout, keyboard language change, Tamil heading and no horizontal overflow).
- actionlint 1.7.7 validated .github/workflows/foundation.yml locally. Gitleaks 8.24.3 scanned 10 existing commits with no leaks found. The workflow contains read-only CI jobs and no deployment. A hosted CI run awaits publication.

Final backend run after the Antardasha duration assertions: 65 passed in 2.69 seconds, 0 failed/skipped. Ruff passed and confirmed 15 formatted Python files. Mypy passed on 11 source files. Both JSON intake templates, the profile template, fixture manifest path and board row counts were checked.

Actual checkout verification: docker compose config --quiet and up --build -d --wait passed. All four astro-dev services reported healthy. Development alembic current --check-heads returned 0001_baseline after upgrade. The web shell on port 3000 returned 200 with the service available, and backend readiness on port 8000 returned ready. The complete working-tree Gitleaks dir scan found no leaks. The isolated verification stack was stopped with its volume preserved. git diff --check passed and the Git index was empty.

### S0-07 Increment 2 · 1 December 2026

Rebuilt the test image from the current working tree on main (HEAD ca14532) with docker build -q --target tests -t astro-s007-intake-tests apps/backend. Ran docker run --rm --network none astro-s007-intake-tests python -m pytest -p no:cacheprovider -q tests/golden: 4 passed in 0.11 s. These cover deterministic mathematics and the known portion of TC-DASHA-01.

A separate read-only PowerShell check parsed the plan A.1/A.2 name-to-index tables and all D.1 sign-relative DMS entries. After converting each to integer mas, integer segment division reproduced all 13 recorded Nakshatra/Pada pairs. The absolute difference between the two node longitudes was 648,000,000 mas (180 degrees). This checks the plan transcription internally. No private original, independent chart, ephemeris comparison, flag verification or mean/true-node selection was available for this run.

TC-REF-01 source review: visually compared the owner-supplied chart preview with plan v1.2 D.1 and D.2. All 13 sign/longitude/Pada tuples agree. Some Nakshatra labels use different spellings; no language-review or literal-text equivalence is asserted. The displayed Jupiter balance and nine listed Dasha dates agree with the transcription. D.2 supplies the end-date interpretation; the preview does not label the date column. These observations verify transcription only. No birth instant, time zone, place, ayanamsha, node setting, source software/version, use permission or human reviewer sign-off was evidenced by the preview. No external ephemeris comparison was run. Rebuilt the backend test image and ran python -m pytest -p no:cacheprovider -q tests/golden with networking disabled: 4 passed in 0.04 s.
S0-07 Increment 2 follow-up: a read-only identity check matched the available preview to its previously reviewed Git blob. The exact supplied path was absent. Ran docker build -q --target tests -t astro-s007-intake-tests apps/backend and docker run --rm --network none astro-s007-intake-tests python -m pytest -p no:cacheprovider -q tests/golden: 4 passed in 0.03 s. Manifest JSON parsed with TC-REF-01 blocked. No independent run, provider/version, numerical discrepancy or D.5 tolerance result is available.
Reference-only clarification: exact input/settings path absent; available output preview matched the previously reviewed blob. Rebuilt the backend test image and reran pytest -p no:cacheprovider -q tests/golden with container networking disabled: 4 passed in 0.03 s. No D.5 comparison executed.
Owner-unavailability checkpoint: verified the existing preview matches the previously reviewed artifact. Rebuilt the backend tests target and ran pytest -p no:cacheprovider -q tests/golden with networking disabled: 4 passed in 0.04 s. No new private inputs, inferred settings or independent D.5 comparison.

S0-12 Increment 2, 1 December 2026. PowerShell checked five scenarios, three routes, accountable roles, ten added local references, board gates and the blocked TC-REF-01 manifest entry. All passed. git diff --check passed with line-ending notices. The initial Python checker could not load its standard library. The GNU licence site timed out on recheck; the upstream Swiss licensing notice and Professional contract were accessible. Documentation-only assessment; no provider or numerical comparison executed.

S0-12 Increment 4, 1 December 2026. PowerShell resolved 13 local links and their applicable anchors and checked three delivery targets, three licensing routes, both blocked board tasks and the blocked TC-REF-01 manifest entry. Primary-source references were reviewed online. git diff --check passed with line-ending notices. Documentation-only assessment; no runtime or independent astronomical comparison executed.

## Planning reconciliation · 2 December 2026

Documentation checks resolved 77 repository-local Markdown links and their heading anchors. Compared identifier sets in each edited document with HEAD and found no lost requirement, decision or task IDs. All 20 SRS gap IDs appear in the prioritized checklist. A targeted search found no old phased or web-first delivery statements in the active contributor guides, execution prompts, architecture guides or corrected report. git diff --check passed with line-ending notices. Earlier runtime results retain their original dates; no product tests were run for this documentation change.

## Golden-manifest and hosted mobile assessment · 2 December 2026

At HEAD a2212e9, `node scripts/check-golden-manifest.mjs` passed for two case records and one public SHA-256 baseline. `node --test scripts/check-golden-manifest.test.mjs` passed 9/9, including malformed dates with a matching checksum, status promotion, missing fields and unapproved paths. `docker build --target tests -t astro-s0-manifest-check apps/backend` succeeded after starting the local Docker engine. `docker run --rm --network none astro-s0-manifest-check python -m pytest -p no:cacheprovider -q` passed 65/65 in 4.88 s, including the existing golden arithmetic tests. No original inputs, independent astronomical comparisons, private artifact hashes or release signatures were used.

Documentation verification passed for 67 local links with applicable anchors, both board states and the baseline checksum against the committed fixture at HEAD. git diff --check passed with line-ending notices.

## Mobile foundation verification

3 December 2026, Windows, main at c7c9a1a; working tree clean before audit. Plan v1.3 D-19 and the current directory blueprint govern mobile; the prior v1.2 platform timing is historical. The recorded owner decision keeps the ephemeris on the server.

Commands run from the repository root:

```powershell
git status -sb
git ls-files -- apps/mobile
git log -1 --format='%h %s' -- apps/mobile
Get-ChildItem -Force apps | Select-Object Name,Mode
node -v
npm.cmd -v
node -e "const fs=require('node:fs'); for (const n of ['package.json','package-lock.json','yarn.lock','pnpm-lock.yaml','tsconfig.json','app.json','app.config.js','app.config.ts','node_modules/expo/package.json']) console.log(n,fs.existsSync('apps/mobile/'+n));"
node -e "const fs=require('node:fs'); const platform=process.argv[1]; const manifest='apps/mobile/package.json'; if (!fs.existsSync(manifest)) { console.error(platform+': BLOCKED before export - mobile package manifest absent'); process.exitCode=2; }" android
node -e "const fs=require('node:fs'); const platform=process.argv[1]; const manifest='apps/mobile/package.json'; if (!fs.existsSync(manifest)) { console.error(platform+': BLOCKED before export - mobile package manifest absent'); process.exitCode=2; }" ios
```

Git returned no tracked mobile files or reachable path history on this branch. The apps directory contained backend and web. Repository file inventory located the JS manifest, npm lockfile and TypeScript configuration under apps/web only. Node v24.21.0 and npm 11.19.0 were available. All nine mobile path probes returned false. Mobile package manager, Expo SDK, React Native/React peer compatibility, TypeScript settings and build scripts are unconfirmed. Installation/lock verification, typecheck and resolved Expo config were skipped because there is no app to run them against.

| Platform | Export prerequisite | JS export | Native compilation / device |
|---|---|---|---|
| Android | Independent manifest probe returned BLOCKED | Skipped before Metro | Unrun. Java available; adb and gradle absent from PATH, Android SDK environment variables unset, default SDK and adb paths absent. |
| iOS | Independent manifest probe returned BLOCKED | Skipped before Metro | Unrun. Windows host with neither xcodebuild nor xcrun on PATH. |

Host checks used `Get-Command` for java, adb, gradle, xcodebuild and xcrun; checked ANDROID_HOME and ANDROID_SDK_ROOT and tested Android/Sdk and platform-tools/adb.exe under LOCALAPPDATA. Native tool limitations are separate from the missing JS project. No mobile dependencies were installed and no runtime or device test was executed.

## Mobile foundation Increment 2

3 December 2026, Windows, Node v24.21.0 and npm 11.19.0. The official npm template package expo-template-blank-typescript@58.0.37 supplied the compatible dependency set. The shell pins Expo 58.1.1, React 19.3.0, React Native 0.88.1, TypeScript 6.0.3 and @types/react 19.3.0. The entry point displays ASTRO. One mobile npm lockfile records the transitive graph.

PowerShell commands from apps/mobile:

```powershell
npm.cmd install --package-lock-only --registry=https://registry.npmjs.org --no-fund --no-audit
npm.cmd ci --registry=https://registry.npmjs.org --no-fund --no-audit
npm.cmd ls --depth=0
npm.cmd run typecheck
$env:EXPO_NO_TELEMETRY='1'
$env:EXPO_OFFLINE='1'
npm.cmd run config:public
npm.cmd run export:android
npm.cmd run export:ios
node -e "const fs=require('node:fs');const assert=require('node:assert/strict');for(const p of ['android','ios']){const dir='dist/'+p+'/';const m=JSON.parse(fs.readFileSync(dir+'metadata.json'));assert.deepEqual(Object.keys(m.fileMetadata),[p]);const b=m.fileMetadata[p].bundle;const n=fs.statSync(dir+b).size;assert.ok(b.endsWith('.js') && n>0);console.log(p,n,'bytes');}"
```

Clean install added 472 packages and preserved the lockfile SHA-256. Dependency listing and strict typecheck passed. Public config resolved ASTRO version 0.1.0, SDK 58.0.0 and both platforms. An initial config invocation encountered a sandbox denial writing Expo telemetry cache; the recorded offline command with telemetry disabled passed.

| Platform | Development JavaScript export | Native compilation | Device / simulator |
|---|---|---|---|
| Android | PASS, 710 modules, one 3,900,647-byte JS bundle | Unrun | Unrun |
| iOS | PASS, 709 modules, one 3,893,704-byte JS bundle | Unrun | Unrun |

Both export commands used --dev and separate output directories. The metadata check verified the single platform key and existing nonempty JS file per export. Dependencies, local Expo state and exports are ignored by Git. No signing, production build or store operation was performed.

4 December 2026 · S0-12 provenance. Read-only artifact inspection used curl.exe -fsSL --retry 1 --connect-timeout 10 --max-time 90 URL, Python hashlib.sha256(bytes).hexdigest(), zipfile.ZipFile and PyPI /pypi/NAME/VERSION/json. Compared actual length and digest with urls[].size and urls[].digests.sha256. Skyfield 1.53 and sgp4 2.25 matched. Initial jplephem, certifi and tzdata downloads failed; NumPy JSON was incomplete. Node fetch retries for missing wheels, NAIF and SSD timed out. IERS external snapshot fetches failed. NAIF's published MD5 and NumPy's index SHA-256 were separately read from publisher pages. No local verification is claimed for them. docker ps could not reach the Docker daemon. Checked current backend lock package names and the absence of apps/backend/.venv. No package installed, provider invoked or astronomical case executed.

5 December 2026 · S0-12. For each unresolved manifest URL used `curl.exe --proto =https --fail --silent --show-error --connect-timeout 8 --max-time 35 URL` (at most two attempts). Compared hashlib.sha256(stdout).hexdigest() with index_sha256 and length with published size; inspected matched wheels in memory with zipfile. Three matches; NumPy, DE440s and finals2000A.all returned curl 28 twice each; Leap_Second.dat returned curl 35 once. No received complete artifact had a checksum mismatch. No TLS bypass, binary execution, dependency installation or astronomical run.

### S0-12 public proposal and targeted retry · 5 December 2026

Artifact check used curl.exe with HTTPS-only redirects, --fail, --connect-timeout 10 and --max-time 55 for the four permitted artifacts and their publisher metadata. All four artifact requests returned exit 28 with DNS-resolution timeout. A separate Node fetch attempt with a 15-second abort deadline returned getaddrinfo ENOTFOUND for all four hosts. No complete artifact bytes were available to hash or inspect. The first automatic approval review timed out before execution; the permitted approval retry launched the curl checks.

Official pages were separately inspected for the exact NumPy SHA-256, DE440s MD5 and Moon/Earth published intervals, EOP MJD 60676.00 and 60677.00 records and flags, and leap-table offset/expiry. Publisher-text checks passed for the proposed epoch. Local byte checks, SPK metadata checks and runtime compatibility remain BLOCKED/UNTESTED as recorded in the manifest. No provider, Horizons query or dependency installation ran. Pre-apply checks passed for manifest JSON, epoch/target/centre/status invariants, the four selected retry records, preservation of the other five wheel records, seven staged file hashes, append-only Markdown, link syntax, whitespace and unchanged dependency manifest/lock hashes. Post-apply Git and hash checks are required before reporting completion.

### M03 synthetic comparison verification

5 December 2026. Used the existing local Docker image with networking disabled, a read-only backend mount and no dependency installation. From the repository root, the following PowerShell commands reproduce the checks.

```powershell
$backend = (Resolve-Path apps/backend).Path
$runner = @('run','--rm','--pull','never','--network','none','--mount',"type=bind,source=$backend,target=/work,readonly",'-w','/work','astro-s0-manifest-check')
docker @runner python -m pytest -p no:cacheprovider -q tests/golden/test_synthetic_comparison.py
docker @runner python -m pytest -p no:cacheprovider -q tests/golden
docker @runner python -m pytest -p no:cacheprovider -q
docker @runner ruff check --no-cache tests/golden
docker @runner ruff format --no-cache --check tests/golden/synthetic_comparison.py tests/golden/test_synthetic_comparison.py
docker @runner mypy --cache-dir /tmp/mypy tests/golden/synthetic_comparison.py
git diff --check
```

Executed the six container commands sequentially in one offline container. Pytest passed 23 focused, 27 golden (including four existing regressions), and 88 backend tests. Ruff lint passed, both new files passed formatting, and mypy passed for the harness. Synthetic fixtures exercise wraparound, inclusive boundaries, values just outside each limit, invalid longitudes, UTC and convention mismatches, configurable limits and repeatability under reduced decimal precision. These checks establish comparison behaviour only. Independent astronomical accuracy remains unverified.

### S0-12 four-artifact provenance recheck

5 December 2026. For each pinned URL the local verifier ran `curl.exe --proto =https --fail --silent --show-error --connect-timeout 8 --max-time 75 --retry 1 --retry-max-time 85 --output <temporary-file> <official-url>`. All four returned 0. Python standard-library checks counted and hashed complete bytes, parsed the little-endian DAF/SPK summaries and inspected fixed-width EOP and leap-table rows. The initial sandbox Python invocation failed before retrieval because its standard library was unavailable. The approved host run completed and temporary artifact directories were removed.

The [candidate manifest](../../decisions/ephemeris-candidates.json) records exact digests, sources and sizes in the artifact entries and provenance recheck. All four size/hash pairs matched their previous snapshots. Moon 301 and Earth 399 each use centre 3, J2000 frame 1 and SPK type 2, with ET interval -4734072000 to 4735368000 seconds from J2000. This spans the proposed 2025-01-01 UTC epoch. At MJD 60676 and 60677 both Bulletin A polar motion and UT1 flags were I and the Bulletin B UT1 values were populated. The effective leap row gives TAI minus UTC of 37 seconds; Bulletin 72 expires 2027-06-28. Time data have no independently established publisher digests. Manifest assertions checked sizes, digests, epoch evidence and open execution/owner gates. The review inspected metadata only. No dependency was installed or public case executed.

5 December 2026. S0-12 configuration desk review. Python standard-library JSON assertions passed for the draft request parameters, single UTC epoch, both SPK descriptors, two tolerances and all five manifest gate values. Case BLOCKED, proposal awaiting review, calculation unexecuted, counsel and owner pending. No numerical comparison performed. [Detailed review](../../decisions/DECISION_REGISTER.md#s0-12-public-case-configuration-review).

5 December 2026, S0-12. PowerShell ConvertFrom-Json assertions passed for blocked case, proposed configuration, unexecuted calculation, unsubmitted request, runtime limitation and pending counsel/owner dispositions. [Disposition intake](../../decisions/DECISION_REGISTER.md#s0-12-astronomy-lead-disposition-intake).

5 December 2026. S0-12. Static JSON checks verified case identity, leap-table epoch offset and expiry, four AI dispositions, thresholds, unresolved remote ID and execution/approval gates. No request submitted or numerical case run. [Reviewer evidence](../../decisions/DECISION_REGISTER.md#s0-12-dated-ai-technical-review).

5 December 2026, S0-04 mobile Increment 3. From apps/mobile: npm.cmd run typecheck and npm.cmd run config:public passed. With EXPO_OFFLINE=1 and EXPO_NO_TELEMETRY=1, npm.cmd run export:android bundled 710 modules and npm.cmd run export:ios bundled 709. A Node component-logic smoke check transpiled the actual entry point with TypeScript, stubbed native components and state, invoked both buttons and verified headings and selected states for English to Tamil to English. No native compilation, device execution or assistive-technology test was performed.

### S0-04 mobile Increment 4 accessibility verification

5 December 2026. FR-12.1, FR-32.2 and FR-32.4, current plan v1.3. Commands run from apps/mobile using existing dependencies.

- npm.cmd run start -- --go --lan --port 8081 started Metro on the host Wi-Fi address in Expo Go mode. Expo network lookup and telemetry were disabled. Host LAN GET /status returned packager-status:running. GET / with expo-platform: android and Accept: application/expo+json returned an SDK 58 manifest; GET of launchAsset.url returned HTTP 200 (3,903,288 bytes).
- npm.cmd run typecheck, npm.cmd run typecheck -- --noUnusedLocals --noUnusedParameters --noImplicitReturns, and npm.cmd run config:public passed. npm.cmd pkg get scripts.lint returned an empty object. Mobile has no configured lint task.
- One-off node - component smoke check transpiled index.tsx, stubbed native components and React state, invoked both controls and checked English/Tamil headings against web resources, visible and accessible names, button roles, unique selected state and 48-unit minimum height. All assertions passed. Native layout, speech and focus require observation.
- Android physical phone: USER VERIFICATION REQUIRED. On the same Wi-Fi, scan the Metro QR in Expo Go. Record Android and Expo Go versions, switching both ways, button reachability and Tamil clipping at largest system font size, TalkBack swipe order, exact announcements and activation. Record hardware keyboard focus and activation if available, otherwise mark untested.
- iOS: UNVERIFIED. No iOS native execution, enlarged-text observation or VoiceOver evidence supplied. No native build or deployment in this increment.

**Android physical-device evidence, 5 December 2026.** Reviewed 12 timestamped frames from the owner's 12.99-second Expo Go recording. At 0.5 s the heading is Devotional companion and English is highlighted. At 1.6 s the heading is பக்தித் துணை and தமிழ் is highlighted. At 3.7 s the English heading and highlight return. Both labels fit at the demonstrated size. The developer menu shows project SDK 58.0.0. Android OS and Expo Go client versions were not established. The decoded PCM audio yielded 191,983 samples with peak amplitude zero. TalkBack speech, keyboard navigation and the system's maximum font setting require separate observations. iOS VoiceOver remains UNVERIFIED. No reproducible application defect identified. No source changes or application test rerun for this evidence update.

### S0-04 Android accessibility recheck

5 December 2026. The submitted form contained answer choices only. No additional phone result, keyboard availability or defect was reported. The earlier recording confirms both language transitions and button visibility at the recorded size. Maximum-font Tamil readability and button reachability, spoken names and selected state for both buttons, focus after switching and hardware keyboard behavior remain unverified. iOS VoiceOver remains UNVERIFIED.

From apps/mobile, npm.cmd run typecheck and npm.cmd run config:public passed (SDK 58). Offline npm.cmd run export:android succeeded (710 modules). A one-off node - component check exercised en/ta/en with stubbed native controls and state. It verified both translated headings, explicit names, button roles, exclusive selection, heading/English/Tamil component order, ScrollView, wrapping buttons, minimum 48-unit height and text scaling without line limits. Native traversal, speech and maximum-font rendering still require device evidence. No application change was made in this recheck.

### S0-04 Android device results reported by owner

5 December 2026. Physical Android phone, Expo Go. Owner-reported PASS for app launch, English heading, Tamil heading after switching, both buttons reachable at the tested large system text size, TalkBack announcing both controls and the selected language, and absence of clipping, overlap or inaccessible controls. The exact font setting and spoken wording were not supplied. Logical focus order is explicitly NOT VERIFIED. Physical keyboard testing was not reported. iOS VoiceOver remains UNVERIFIED. Documentation-only intake; no application change or automated suite rerun.

### S0-04 Android TalkBack selection and overlay

5 December 2026. Owner-verified on physical Android in Expo Go. Selecting Tamil spoke "Selected Tamil" (PASS). Selecting English spoke "English" (label PASS); the owner separately confirmed English selection. All seven earlier Android passes stand. Forward traversal included "Tools" and "Image"; the complete sequence, reverse order and focus immediately after activation are unverified.

The earlier device recording shows Expo Go's developer menu with its "Tools button" toggle enabled at about 9 seconds. This identifies an Expo control corresponding to Tools. The specific native node that spoke Image is unresolved. The ASTRO home screen renders text and two language buttons and declares no image or Tools label. No app defect reproduced. To isolate the extra stops, disable Tools button in that menu, dismiss it and repeat the same traversal. Record the highlighted element for Image if it persists, the focus location immediately after switching, and the reverse sequence. iOS VoiceOver remains UNVERIFIED.

From apps/mobile, npm.cmd run typecheck passed. A one-off node - smoke check transpiled index.tsx, stubbed native primitives and React state, and checked en/ta/en transitions, button roles, names, exclusive selection and absence of Tools/Image in the app component tree. Native speech and focus observations come from the device tester only.

**Tools disabled, owner observation.** On physical Android the tester heard only "astra" after disabling the Expo Go Tools button. The screen has an ASTRO text element. The focused element and whether a swipe was performed were not reported. Neither Tools nor Image was reported in this observation; Image attribution, traversal and focus after language switching remain unresolved. All prior passes stand.

**Android swipe follow-up, Tools disabled.** The tester reported swiping right or left and hearing "tamil , selected english button double tab to activate". Both language controls are reachable by TalkBack in this test. English selection, button role and an activation hint were heard. The tester did not map each utterance to a particular swipe or observe the focus outline immediately after activation. All prior passes stand; complete reverse order and post-activation focus remain unverified. No reproducible app defect reported.

S0-04 Increment 4, Android TalkBack (Tools disabled). User-verified PASS: immediately after selecting Tamil, focus stayed on the Tamil button. Exact reverse traversal order remains unverified. Earlier passes stand; iOS VoiceOver remains unverified.

**Android reverse traversal, user-verified PASS.** With the Expo Go Tools button disabled and focus on selected Tamil, the first left swipe reached English with an activation hint (reported as "english doubt tap to select"). The next left swipe reached the Tamil heading (reported as "bakthi thunai heading"). Observed sequence: Tamil button, English button, பக்தித் துணை heading. This verifies the two tested transitions. Earlier device passes stand.

### S0-09 mobile language-switch regression

S0-09 mobile language-switch regression completed. From apps/mobile, npm.cmd test passed (1 test, 0 failures) and npm.cmd run typecheck passed. The owner reports Android font/display and physical-keyboard passes. Prior TalkBack observations stand. iOS VoiceOver remains UNVERIFIED.

The Node component test exercises the registered home screen with stubbed native components and state. It invokes both actual press handlers and checks the heading, both accessible button names, and exclusive selection in all three states. Physical evidence: Android phone running Expo Go, project SDK 58.0.0. The earlier owner recording shows English at 0.5 s, Tamil at 1.6 s and English again at 3.7 s. No separate screenshot attachment or reference, phone model, Android OS version, Expo Go client version, exact font/display values or keyboard sequence accompanied this follow-up. The keyboard and font/display passes are owner reports; the recording establishes only the visible states at its recorded size.

### S0-10 mobile CI integration

Local Windows verification used Node v24.21.0 and npm 11.19.0 in a fresh temporary copy of the mobile files, including the working-tree test and package script. npm.cmd ci passed (472 packages added; npm reported three moderate vulnerabilities). npm.cmd test passed (1 test, 0 failures). npm.cmd run typecheck passed. Offline actionlint 1.7.7 passed on .github/workflows/foundation.yml. YAML assertions compared existingx jobs, triggers and permissions with HEAD and confirmed the independent mobile job, Node version, working directory, lockfile path, command order and normal failure propagation. git diff --check passed. Hosted Linux execution is UNVERIFIED. Publication requires the mobile package script and regression test alongside the workflow.

### S0-09 mobile dependency audit triage

5 December 2026. From apps/mobile, npm.cmd audit --package-lock-only --json exited 1 with three moderate package entries and zero low, high or critical entries. This matches the clean-install count. There are two distinct advisory IDs on one locked dependency path: astro-foundation-mobile -> expo@58.1.1 -> @expo/fingerprint@0.22.0 -> minimatch@10.2.6. npm propagates the minimatch finding to its two parents. The previous install summary did not list IDs, so only the count can be compared historically.

| Advisory | Exposure at the locked version | Published fix |
|---|---|---|
| [GHSA-g3hv-75wg-m249 / CVE-2026-118764](https://github.com/advisories/GHSA-g3hv-75wg-m249) | Resource exhaustion during glob processing. Installed fingerprint/build/utils/Path.js constructs Minimatch objects from ignore patterns. Fingerprinting untrusted repository configuration could consume developer or CI resources. | 11.0.1 for this advisory |
| [GHSA-c859-jr93-m5j4 / CVE-2026-140006](https://github.com/advisories/GHSA-c859-jr93-m5j4) | Incorrect literal escaping can broaden or narrow file matches when callers use escape(). Source search found no matching escape call in the installed fingerprint build JS. Reachability in this path is unconfirmed. | 11.0.8 for both advisories |

npm.cmd ls expo @expo/fingerprint minimatch --package-lock-only --all and inspection of package-lock.json confirmed the path. Expo is a production dependency and exposes fingerprinting via expo/fingerprint.js. The mobile entry point uses Expo registration and its language picker supplies no glob or filename input. No user-triggered on-device path was identified. This source review did not inspect a production binary. The current mobile job runs installation, a component test and TypeScript; none explicitly requests fingerprint generation. Review changes to fingerprint ignore patterns when running project tooling on contributed code.

Registry checks (npm.cmd view) found @expo/fingerprint@latest at 0.22.0 requiring minimatch ^10.2.6. The patched major is outside that range. Node 24 satisfies minimatch@11.0.8's engine requirement. Prefer an upstream Expo-compatible fingerprint release supporting the patched dependency. A narrowly scoped override would need separate clean-install, fingerprint output/ignore-pattern, test, typecheck and platform export validation. npm suggests expo@52.0.49, a downgrade across six SDK majors requiring reassessment of React, React Native and Expo Go compatibility. No downgrade, override or forced fix was applied. Lockfile SHA-256: 6ee7e2527ebbd191db9d9cc9d96c05f1993b12fd01dee1493de8fa5d82cb939f.

### S0-09 isolated fingerprint compatibility check

6 December 2026. Registry checks showed Expo SDK 58.1.1 and latest @expo/fingerprint 0.22.0 still request minimatch ^10.2.6 through fingerprint. Used temporary mobile copies and scoped each override to @expo/fingerprint. Baseline npm audit reported three moderate package entries; minimatch 11.0.8 removed those but returned three low entries from GHSA-3924-r96c-gp9w and its parent chain. The 11.0.10 candidate returned zero findings. Against baseline its lock added @isaacs/nonrecursive-glob-match 1.1.0 and changed minimatch 10.2.6 to 11.0.10.

All three configurations passed npm ci, npm test, npm run typecheck, npm run export:android and npm run export:ios. On 11.0.10, the development exports bundled 710 Android and 709 iOS modules. Expo createFingerprintAsync returned b09b87646b9600937f5b2cd1ce5305b8293b86f4 for all three. The final candidate matched all 18 baseline source identifiers and hashes. Six isIgnoredPath cases matched baseline for recursive inclusion, negation, extension exclusion, hidden directories, brace alternatives and nested directory exclusion. This is local development tooling evidence; native builds, devices and production updates were outside the experiment.

### S0-09 mobile override adoption

6 December 2026. Applied the @expo/fingerprint-scoped minimatch 11.0.10 override in apps/mobile. npm.cmd install --package-lock-only --ignore-scripts --no-audit regenerated a lock matching the isolated candidate. Reviewed the diff: minimatch moves from 10.2.6 to 11.0.10, adds @isaacs/nonrecursive-glob-match 1.1.0 and tightens the brace-expansion range. No other resolved package version changed.

From apps/mobile: npm.cmd ci --no-fund installed 473 packages; npm.cmd audit found zero vulnerabilities; npm.cmd test passed one component test; npm.cmd run typecheck passed. Before the edit and after the clean install, expo/fingerprint createFingerprintAsync returned b09b87646b9600937f5b2cd1ce5305b8293b86f4 with the same 18 source identifiers and hashes. npm.cmd run export:android and npm.cmd run export:ios passed (710 and 709 modules respectively). These were local development JavaScript exports.

Removal criterion: when a supported Expo/fingerprint release resolves a patched minimatch without the override, regenerate the lock in an isolated copy without the override. Require a clean audit, correct dependency resolution, equivalent fingerprint and ignore-pattern behavior (explain any upstream changes), passing component/type checks and both development exports before removal.

6 December 2026. S0-10 hosted mobile CI VERIFIED for push commit 327312ea998acccdcd2458e3e0120492edfa6c01 containing the scoped override and regenerated lockfile. [Foundation run 21](https://github.com/Nithujans/astro-devotional-companion/actions/runs/47608943704), [mobile job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/47608943704/job/145953919254): SUCCESS. Step 4 npm ci, step 5 npm test and step 6 npm run typecheck each completed successfully.

6 December 2026. S0-10 final hosted outcome for commit 327312ea998acccdcd2458e3e0120492edfa6c01: the [integration job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/47608943704/job/145953919166) completed successfully. All 14 reported steps passed, including Compose startup, Alembic upgrade/downgrade/upgrade, the readiness request and the grouped web check displayed as “Run npm ci”. No failed or skipped steps. All four jobs in [foundation run #21](https://github.com/Nithujans/astro-devotional-companion/actions/runs/47608943704) succeeded: integration, backend, secrets and mobile.

### S0-10 hosted Gitleaks verification — 6 December 2026

[Foundation run 24](https://github.com/Nithujans/astro-devotional-companion/actions/runs/47674113011) tested commit 175bacdefefacc5c8a5f0003ea17207ed94ceaee with the reviewed fingerprints. The [secrets job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/47674113011/job/146159787736) passed. Backend, integration and mobile passed. Only commercial-compliance failed, at step 7, Check commercial release eligibility. Commercial release remains blocked.

### S0-07 book-backed calculations — 8 December 2026

M05: Santhanam, BPHS vol. 2, chapter 51 (PDF p. 128), Venus/Venus first subperiod is 40 months. M07 BR-07.2: Patel, Navamsa in Astrology, printed p. 7 (PDF p. 11), all 108 table entries checked with known sidereal longitudes at the lower boundary, midpoint and final integer milliarcsecond, plus 360-degree wraparound. The shared endpoint belongs to the next interval under ASTRO's convention.

From apps/backend, python -B -m pytest -p no:cacheprovider -q tests/golden/test_book_calculations.py passed 2 tests; the same command targeting tests/golden passed 29. Used locally available pytest with plugin autoload disabled. From repository root, node scripts/check-golden-manifest.mjs passed and node --test scripts/check-golden-manifest.test.mjs passed 9 tests. No profile, calendar end date, planetary position, or reviewer approval was established.

### S0-07 — BPHS Mrigasira birth balance, 8 December 2026

Visually checked Santhanam, BPHS vol. 2, ch. 46, verse 16, printed pp. 508–509 (PDF pp. 18–19). Page 508 uses elapsed and total time for the Moon's passage through Mrigasira, ruled by Mars (7 years). It prints elapsed 58 ghatis 15 palas or 3415 palas, total 59 ghatis 31 palas or 3571 palas, and an intermediate product of 24435. At 60 palas per ghati the elapsed count is 3495; the total 3571 is consistent. Neither 3495 × 7 = 24465 nor 3415 × 7 = 23905 equals the printed product.

Using the printed ghati/pala pairs gives 76 palas remaining and an exact balance of 532/3571 years. With 12 months/year, 30 days/month, 60 ghatis/day and 60 palas/ghati, rounding to the nearest pala reproduces the printed balance of 0 years, 1 month, 23 days, 37 ghatis, 55 palas. This checks the worked result under the stated conversion assumptions, without treating the intermediate misprints as inputs.

Page 509 introduces a separate longitude-based approach and gives a 13°20′ Nakshatra span. ASTRO birth_balance accepts integer sidereal Moon longitude in milliarcseconds and scales the remaining arc fraction. The p. 508 example supplies no longitude for the birth instant. No book-backed engineering test added; no inferred longitude, calculation change, new acceptance case or gate change.

### S0-07 — BPHS longitude-based Ketu balance, 8 December 2026

Santhanam, BPHS vol. 2, ch. 46, printed p. 510 (PDF p. 20) gives the Moon at Sagittarius 13°00′, Moola fourth pada. The Sagittarius (Dhanu) column for 13°00′ on PDF p. 21 reads 0 years, 2 months, 3 days; printed p. 513 (PDF p. 23) repeats the Ketu balance in prose. The table lookup is exact at the supplied minute. Remaining arc 20′ out of 800′ gives 7/40 years for Ketu, exactly 63 days using 360 days/year and 30 days/month. No rounding, interpolated longitude or civil-date conversion was used.

From apps/backend: python -B -m pytest -p no:cacheprovider -q tests/golden/test_book_calculations.py::test_bphs_moola_ketu_birth_balance (1 passed); python -B -m pytest -p no:cacheprovider -q tests/golden (30 passed). From root: node scripts/check-golden-manifest.mjs passed; zero independently validated profiles.
8 December 2026 — S0-07: BPHS Sagittarius 13°20′ row verified (Venus, 20 years). Adjacent Ketu result verified separately as an ASTRO integer-boundary regression. Existing gates unchanged. Santhanam vol. 2, ch. 46, PDF p. 21. At 912000000 mas the table gives Venus 20y 0m 0d. At 911999999 mas ASTRO retains Ketu with 7/48000000 years remaining. The second input is below the table resolution. Focused boundary regression: 1 passed. Full tests/golden suite: 31 passed. Manifest check passed with zero independently validated profiles.
8 December 2026 — S0-07: Santhanam BPHS vol. 2, ch. 46, PDF p. 21, Dhanu 13°40′: printed Venus balance 19y 6m 0d. ASTRO returned exactly 39/2 years (234 months), with no rounding. Independent accuracy and reviewer gates remain open. Remaining arc is 780 of 800 arcminutes. Focused birth-balance test passed; full golden suite: 32 passed. Manifest integrity passed.
8 December 2026 — S0-07: BPHS Vol. 2, Ch. 46, PDF p. 22, Sagittarius 27°00′: Sun balance 5y 10m 6d. ASTRO matched exactly; existing gates remain open. The Dhanu Sun block begins at 26°40′. The remaining 780/800 of six years is 117/20 years, exactly 2106 days under the 360-day year and 30-day month. No rounding. Focused case passed; full golden suite: 33 passed. Manifest integrity passed.
8 December 2026 — S0-07: Sagittarius 30°00′ and Capricorn 0°00′ in BPHS Vol. 2, Ch. 46 agree: Sun, 4 years 6 months 0 days. The shared 270° sidereal longitude passed through birth_balance() with exactly 54 months remaining. Dhanu last row on PDF p. 22, Makara first row on PDF p. 21. Focused regression passed; all 34 golden tests passed. Manifest integrity passed; no independent profile added.
8 December 2026 — S0-07: BPHS Pisces 30°00′ closes Mercury at 0y 0m 0d; Aries 0°00′ opens Ketu at 7y 0m 0d. ASTRO normalizes both 360° and 0° to the opening Ketu period. Existing gates remain open. Santhanam vol. 2, ch. 46, PDF pp. 22 and 21 respectively. One milliarcsecond before wraparound ASTRO gives Mercury with exactly 17/48000000 years left (engineering check below table resolution). Focused test passed; full golden suite: 35 passed. Manifest integrity passed.

### S0-07 birth-balance coverage assessment (8 December 2026)

| Behavior | Direct evidence in tests/golden/test_book_calculations.py |
|---|---|
| Period interiors | Sagittarius 13° Ketu 2m 3d, 13°40′ Venus 19y 6m, 27° Sun 5y 10m 6d. BPHS Vol. 2 Ch. 46, PDF pp. 20–23; day comparisons use 360 days/year and 30 days/month. |
| Nakshatra transition | Sagittarius 13°20′ begins Venus at 20y; one milliarcsecond earlier Ketu has 7/48000000 years remaining. The adjacent input is an engineering expectation below printed precision. |
| Raasi continuity | Sagittarius 30° and Capricorn 0° share the Sun balance of 4y 6m. One absolute longitude is exercised. |
| Zodiac wraparound | Pisces closes Mercury at zero in print; Aries opens Ketu at 7y. The function returns Ketu 7y for both 360° and 0°. One milliarcsecond before wrap, Mercury has 17/48000000 years remaining. |

test_calculations.py also exercises a plan-sourced Jupiter interior and the first nine Nakshatra starts. The synthetic start test derives its expected order and durations from the implementation's PERIODS. A shared order or duration error can survive the loop and its 120-year sum check. The 108 Pada boundary checks call segments(), not birth_balance(). Antardasha and D9 tests exercise separate functions.

Remaining arithmetic gap: independently pin the nine-lord order and full durations across the three cycles. One compact parameterized reference based on the Chapter 46 lord table suffices. Include the internal cycle restarts at 120° and 240°; no more isolated Sagittarius interior fixtures recommended. Near-boundary input/display rounding could also select the wrong lord if a future caller passes a rounded displayed longitude; verify that through the eventual caller. The Mrigasira time-based example remains method-incompatible.

Civil-calendar conversion: the suite exercises later anniversaries from a supplied first end; converting an exact birth balance into the first civil end date remains open. Independent astronomy: these tests consume supplied longitudes. Actual birth instant to Moon longitude requires separate provider/reference comparisons. No new fixture or gate change. Full golden suite: 35 passed; manifest integrity passed with zero independently validated profiles.
8 December 2026 — S0-07: all 27 sidereal Nakshatra starts matched the BPHS lord and full duration, including Ketu (7 years) at 0°, 120° and 240°. Arithmetic coverage for supplied longitudes only. Santhanam vol. 2, ch. 46, printed p. 508. Expected values transcribed independently of PERIODS. From apps/backend: python -B -m pytest -p no:cacheprovider -q tests/golden/test_book_calculations.py::test_bphs_balance_at_nakshatra_start (27 passed); python -B -m pytest -p no:cacheprovider -q tests/golden (62 passed). Public manifest integrity passed. Independent profiles and civil end-date conversion remain separate.

### S0-07 first civil end-date review (8 December 2026)

D-07 and BR-05.2 specify calendar-year addition for whole years. birth_balance() preserves the exact fractional years. subsequent_ends() starts at a supplied first end and uses date.replace(year=...) for later anniversaries. Its leap-day regression expects ValueError when the destination date does not exist. No implemented conversion derives the first end. The 360-day year and 30-day month used in BPHS duration comparisons are not an approved civil-date algorithm.

B04 / SRS GAP-04 remains open for the owner to resolve through the Dasha arithmetic contract: order of whole-year/month/day steps, fractional year/month basis, precision and rounding stage/mode, month-end and missing leap-day policy, time zone and endpoint inclusion. For subperiods also specify parent start and allocation of residuals. AC-05.1's provisional one-day tolerance cannot select any of these rules.

The plan example lacks a confirmed birth instant and its first end is supplied as an input. BPHS duration examples lack an independently supported civil end with matching conventions. No new date fixture. Existing golden suite: 62 passed; manifest integrity passed with zero independently validated profiles.

## Supplied-longitude Dasha demo

8 December 2026. Internal M05 demo using the existing birth_balance() function. Sagittarius 13°40′ is 15,220 absolute arcminutes. The API returned Venus, 19 years, 6 months and zero days using 360-day years and 30-day months. English and Tamil labels show the same duration. Evidence covers arithmetic for supplied coordinates only. Civil dates and independent astronomical validation remain open.

| Check | Local result |
| --- | --- |
| Backend pytest, Ruff and mypy | 124 tests passed. Lint passed. mypy reported success for 12 source files. |
| Web typecheck, lint and unit tests | Passed, 2 unit tests. Compose production web build succeeded. |
| Web Edge with PLAYWRIGHT_CHANNEL=msedge and npm run test:e2e | 2 passed, including the live English → Tamil → English demo. Initial exact getByLabel locator timed out for the select. Rerun passed using its accessible combobox role and name. |
| Mobile npm run typecheck and npm test with ASTRO_TEST_API_URL pointing to the LAN backend | Typecheck passed, 2 component tests passed, including the live API result. |
| Mobile npm run export:android | Development bundle exported (713 modules). Expo Metro status returned packager-status:running. See the subsequent physical phone result below. |

Local startup in PowerShell from the checkout, using the PC's current Wi-Fi IPv4 on a trusted LAN:

```powershell
$env:ASTRO_LAN_IP = '<PC Wi-Fi IPv4>'
docker compose -p astro-m05 --env-file .env.example -f docker-compose.yml -f compose.mobile.yaml up -d --build --wait
cd apps/mobile
$env:EXPO_PUBLIC_API_BASE_URL = "http://${env:ASTRO_LAN_IP}:8001"
$env:REACT_NATIVE_PACKAGER_HOSTNAME = $env:ASTRO_LAN_IP
npm.cmd run start -- --lan --port 8081
```

Open http://localhost:3000 on the PC. On the same Wi-Fi, scan the terminal QR with Expo Go or enter exp://<PC Wi-Fi IPv4>:8081 manually. Tap Calculate, then switch languages. Expected Tamil result is **சுக்கிரன் — 19 ஆண்டுகள், 6 மாதங்கள்**.

8 December 2026 · S0-04 physical Android Expo Go. Owner recording shows Virgo 12°40′ returning Moon — 8 years, retained as சந்திரன் — 8 ஆண்டுகள் after switching to Tamil. The Tamil calculator also displayed a result after editing the inputs again. In a subsequent physical Android check, the owner reported Sagittarius 13°40′ displayed “Venus — 19 years, 6 months” in English and “சுக்கிரன் — 19 ஆண்டுகள், 6 மாதங்கள்” in Tamil. Both results PASS. The owner confirmed that switching back to English without recalculating displayed “Venus — 19 years, 6 months”. Physical Android round-trip PASS. No video or frames added to Git.

9 December 2026 · S0-09 mobile calculator regression. After a successful balance, entering 60 arcminutes cleared the stale balance, displayed range guidance in English and Tamil, and sent no additional API request. From apps/mobile, npm test passed all 3 component tests and npm run typecheck passed. S0-04 iOS VoiceOver remains OPEN / UNVERIFIED.

9 December 2026 · S0-09 mobile request recovery PASS (component test, simulated network failure and recovery). Virgo 12°00′ persisted with both localized alerts. Switching languages made no extra call. The Tamil retry sent the same 9,720 arcminutes, cleared the alert and displayed the supplied Moon balance of 8 years, 6 months in both languages. From apps/mobile: npm.cmd test (4/4 passed), npm.cmd run typecheck (exit 0).

9 December 2026 · S0-09 web recovery PASS. Edge exercised the Next.js form with an isolated HTTP backend returning 503 for the balance endpoint. Virgo 12°00′ persisted through English and Tamil errors. Retrying in Tamil after recovery sent the same 9,720 arcminutes, removed the error and displayed the synthetic Moon balance of 8 years, 6 months. From apps/web with PLAYWRIGHT_CHANNEL=msedge: npm.cmd run test:e2e -- tests/e2e/recovery.spec.ts (1 passed, 23.2 s), npm.cmd run typecheck (exit 0). The recovery harness needs free loopback ports 3175 and 3176.

9 December 2026 · S0-10 complete local web browser suite. Ran `docker compose -p astro-m05 --env-file .env.example -f docker-compose.yml up -d --no-recreate --wait`; the existing web, backend, PostgreSQL and Redis containers were healthy, retaining the mobile LAN binding. From apps/web with PLAYWRIGHT_CHANNEL=msedge and WEB_BASE_URL=http://127.0.0.1:3000, ran `npm.cmd run test:e2e` once: 3 workers, 3 passed in 18.9 seconds, exit 0. Shell keyboard navigation and narrow layout (4.7 s) and bilingual live Dasha balance (5.4 s) used Compose. Bilingual failure and retry (11.6 s) used the isolated Next.js server and simulated backend. Hosted GitHub Actions for this suite: UNVERIFIED.

9 December 2026 · S0-10 hosted browser verification OPEN. [Foundation run 33](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48146229242) matched commit 52ebc510a945a81e1d519d168de269b8b29f2782. The [integration job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48146229242/job/147760832106) stopped at the web formatting check before Playwright. Compose startup, migrations, backend readiness, npm ci and ESLint succeeded. npm run format:check flagged apps/web/tests/e2e/dasha.spec.ts and exited 1. Hosted outcomes: shell keyboard navigation — NOT RUN; live bilingual Dasha balance — NOT RUN; bilingual failure/retry — NOT RUN. Previous local Edge result: 3/3 passed.

9 December 2026 · S0-10 local formatting remediation. From apps/web, ran .\node_modules\.bin\prettier.cmd --write tests/e2e/dasha.spec.ts using locked and installed Prettier 3.10.1, then npm.cmd run format:check. Both exited 0; all matched src and tests files passed. The diff wraps two expressions. Hosted outcomes for the corrected revision remain UNVERIFIED pending an authorized push: shell navigation, live Dasha balance, and simulated recovery.

9 December 2026 · S0-10 hosted browser verification COMPLETE. [Foundation run 35](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48244174937), commit f39bf153d636b2dced6fc81a3849696c992a5e9c. The [integration job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48244174937/job/148098436184) passed web formatting and all three Playwright tests in 8.3 seconds. The hosted log reports 3 tests, 2 workers and 3 passes. Matching the three definitions in this commit gives shell keyboard navigation and narrow screen PASS, live bilingual Dasha calculation PASS, and simulated bilingual failure/retry PASS. Mobile and secrets passed. Backend Ruff formatting and commercial release eligibility failed separately.

9 December 2026 · S0-10 backend formatting remediation passed locally. [Run 35 backend log](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48244174937/job/148098436280) flagged only tests/golden/test_book_calculations.py. Ruff 0.17.6 from uv.lock formatted that file. Hosted verification of the fix is pending; commercial release eligibility remains open. The direct Windows working-tree build also reported mixed line endings in app/main.py and app/modules/astronomy/domain/angles.py. Both have LF in Git and were left untouched. Used git -c core.autocrlf=false archive of HEAD with the single formatted file overlaid, verified both affected source blobs against HEAD, and mounted app, migrations and tests read-only in the locked backend test image with networking disabled. Commands inside the container: ruff format --no-cache --check app migrations tests (20 files already formatted, exit 0); python -m pytest -p no:cacheprovider -q (124 passed in 6.04s).

9 December 2026 · S0-10 hosted backend Ruff fix VERIFIED. [Foundation run 37](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48253956641) for commit 711c126fb40aa4ba5758fbba434457a3aa7a06b0: [backend job](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48253956641/job/148130944466) completed successfully. Ruff reported 20 files already formatted. Commercial release eligibility remains open. Hosted pytest: 124 passed in 2.61s. Ruff lint, mypy, offline lock verification and pip-audit also passed.

9 December 2026 · S0-10 reconciled [foundation run 37](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48253956641). Backend, integration, mobile and secrets passed. Commercial release eligibility failed. Sprint 0 remains partially completed; see the [completion report](COMPLETION_REPORT.md).

9 December 2026 · S0-12 [web candidate trace](../../compliance/evidence/web-deps-e868059/REPORT.md). Three dev dependencies confirmed at build time. Standalone package files absent; bundled retention remains unverified in the server and browser. Commercial release remains blocked.

9 December 2026 · S0-12 [private webpack trace summary](../../compliance/evidence/web-deps-e868059/private-build-summary/REPORT.md): three exact lint-tool packages absent from the node and browser compiler graphs. All 23 compiler JS chunks matched the original candidate. Unmatched generated artifacts remain unverified. Commercial release remains blocked.

9 December 2026 · S0-12 recorded three [inventory dispositions](../../compliance/RELEASE_CHECKLIST.md) for candidate e868059. Verified exclusion covers 7 server and 16 browser webpack chunks. Copied or unmatched artifacts lacking provenance remain UNVERIFIED. PowerShell cross-check matched three exact inventory identities, empty per-target hit lists and 23 distinct path/SHA-256 pairs against artifact-evidence.json. Local python -B scripts/compliance/audit.py --gate exited 1 (BLOCKED; 1,292 rows, 685 archives, 15 without collected texts).

9 December 2026 · S0-12 [copied polyfill evidence](../../compliance/evidence/web-deps-e868059/POLYFILL.md). Runtime bytes match both exact upstream npm archive members. The three lint packages have no identified source import or declared runtime dependency path; embedded-code attribution remains UNVERIFIED. Release gate active.

9 December 2026 · S0-12 [polyfill reproduction](../../compliance/evidence/web-deps-e868059/POLYFILL.md). Both upstream-source builds matched the candidate chunk SHA-256. All three tooling packages are VERIFIED EXCLUDED as modules of this polyfill. Other unresolved artifact dispositions and the commercial release gate remain open.

9 December 2026 · S0-12 [launcher provenance](../../compliance/evidence/web-deps-e868059/LAUNCHER.md). The upstream Next.js 16.4.6 generator and candidate config reproduced all 7,878 bytes of server.js. Runtime dependency attribution remains separately scoped. Release gate active.

9 December 2026 · S0-12 [server manifest replay](../../compliance/evidence/web-deps-e868059/SERVER_MANIFESTS.md). Both candidate build outputs reproduced byte-for-byte. The runtime ships the middleware build manifest; the interception rewrite manifest is build-only at the traced path. Commercial release gate active.

9 December 2026 · S0-12 [browser manifest verification](../../compliance/evidence/web-deps-e868059/BROWSER_MANIFESTS.md). Shipped SSG bytes matched across build-ID directories; build manifest generator replay reproduced both distinct digests. Release gate active.

## Internal M05 Mahadasha sequence

9 December 2026

`GET /api/v1/dasha/sequence?longitude_minutes=15220` accepts absolute sidereal longitude in whole arcminutes (0–21599). At Sagittarius 13°40′, `current_remaining` is Venus, 19 years and 6 months. `following_full` lists Sun 6, Moon 10, Mars 7, Rahu 18, Jupiter 16, Saturn 19, Mercury 17 and Ketu 7 years in order. Durations use the balance endpoint’s existing units. Tests also covered the exact Venus start at 800 arcminutes, Mercury → Ketu at 6800 arcminutes, invalid longitudes and compatibility with `/balance`.

Local checks ran from the mounted backend directory in the `astro-s010-ruff` container, with network disabled. The image and checkout `uv.lock` SHA-256 values matched.

| Command | Result |
| --- | --- |
| `python -m pytest -p no:cacheprovider -q tests/test_dasha_api.py` | 5 passed |
| `python -m pytest -p no:cacheprovider -q` | 128 passed |
| `ruff check --no-cache app/modules/dasha tests/test_dasha_api.py` | Passed |
| `ruff format --check --no-cache app/modules/dasha tests/test_dasha_api.py` | 3 files already formatted |
| `mypy --cache-dir /tmp/mypy app migrations` | Passed, 12 source files |

Coverage applies to arithmetic and API behavior for supplied longitudes. Independent astronomical validation and civil-date conversion are outside this increment.

## JyotishGanit accuracy evaluation · 9 December 2026

Isolated CPython 3.12.14, JyotishGanit 0.1.7, Skyfield 1.53, JPL DE421 and pysweph 2.10.3.6 / Swiss library 2.10.03 Moshier. Ran run_evaluation.py --freeze-reference, then run_evaluation.py --repeat. Final result per run: 284 PASS, 146 FAIL, 80 UNVERIFIED assertions; deterministic numerical replay PASS. Exit 1 is the intended failed-adoption result. Six matched-time cases passed 60 D9 placements, 12 main Moon Nakshatra/Pada values, six Tithi ordinals and 54 whole-sign house assignments. London pre-UTC comparison is unverified after time-base investigation. The 2099 birth raises a DE421 range error. After the Moon boundary, Panchanga retains Nakshatra 22 while the main Moon is 23/1, and Dasha starts Moon instead of Mars. Ordinary first-end dates differ by 98 civil days against the declared arithmetic oracle; independent external Kundli dates remain unverified. Settings, exact inputs, source/data hashes and every expected/actual/difference are saved. Script syntax, fixture assertions, retained MIT notice and clean starting production files were checked. [Report and rerun command](../../../tools/jyotishganit-evaluation/REPORT.md).

10 December 2026 · Isolated moon_before tropical trace: `python -B frame-fork/trace_tropical.py` exited 0 in the prepared evaluation environment. Original −1.092772″ gap reproduced; frozen fixture hash verified before and after. [Settings and stage results](../../../tools/jyotishganit-evaluation/frame-fork/REPORT.md#moon_before-geometric-and-apparent-tropical-longitude--10-december-2026).

10 December 2026 · Isolated M03 direct comparison: `python -B frame-fork/compare_direct.py` exited 0; 54 comparable angular assertions passed at 0.01°, one historical case ungraded, one range error. Frozen reference hash preserved. No Dasha oracle used for scoring. [Details](../../../tools/jyotishganit-evaluation/frame-fork/REPORT.md#conditional-server-side-calculation-plan--10-december-2026).
