# S0-12 · Exact npm release inclusion · 9 December 2026

Candidate commit `e868059a21ca86aca9a498401cc5a4c2650067db`, build ID `DwssYqvZSnXQIzDzdDt5u`. Verification began with clean main at `ef4063822b6086dc9773e60e0431528454e7a0b2`; apps/web, apps/backend and apps/mobile had no differences from the candidate. [Baseline file hashes](../artifact-evidence.json). Local release image ID before and after: `sha256:163724986dd04e575ae5c5324fdffc0f10364799f4c3c7bf21564181d44f3879`.

## Entry paths

| Web package | Direct dependency paths from the web root (versions and every peer-expanded path in linked JSON) | Root scope | Installed directory in final web image | Classification |
|---|---|---|---|---|
| @humanfs/types 0.15.0 | eslint → @humanfs/node → types; eslint → @humanfs/node → @humanfs/core → types | devDependencies | No | DEV-ONLY; HumanFS uses the type declarations. |
| esrecurse 4.3.0 | eslint → eslint-scope → esrecurse | devDependencies | No | DEV-ONLY; eslint-scope uses the visitor. |
| natural-compare 1.4.0 | eslint → natural-compare; typescript-eslint → @typescript-eslint/eslint-plugin → natural-compare | devDependencies | No | DEV-ONLY; ESLint and the TypeScript ESLint plugin depend on the comparator. |

[All root-to-package paths](dependency-paths.json) records 26, 13 and 14 distinct acyclic paths respectively, including peer edges. Every path starts under devDependencies via ESLint, typescript-eslint or @next/eslint-plugin-next. The npm tree collapses shared nodes. The expanded paths resolve installed lock entries and stop at peer cycles. For each exact package spec P, recorded `npm explain P` and `npm ls --all P` inside the candidate web builder and in apps/mobile. Mobile returned “No dependencies found matching” and an empty tree for each; its lock contains no target package. The FastAPI workspace uses Python/uv and has no npm dependency graph. Its runtime Docker stage uses `uv sync --locked --no-dev --no-install-project`. The Next standalone server is covered by the web image check.

Web build stage uses Node v24.23.0, npm 11.21.3, `npm ci` including dev dependencies and `npm run build` (Next.js 16.4.6, webpack). Runtime sets NODE_ENV=production and copies .next/standalone, .next/static and public. There is no separate runtime npm install.

```sh
docker run --rm --network none astro-trace-web:e868059 sh -c 'find /web -type d \( -name esrecurse -o -name natural-compare -o -path "*/@humanfs/types" \) -print'
```

Output: empty. The [baseline trace](../REPORT.md) also checked package-path matches and exact source hashes. This establishes directory absence independently of bundle attribution.

## Compiler results

One private, network-disabled production build ran in a disposable writable container from the original builder, under /web, with a temporary read-only Next config mount. The instrumentation preserved standalone output, started with a fresh .next directory, and captured modules and incoming requests before optimization, final and concatenated modules, and emitted chunk hashes. Evidence was written to a separate private mount. No source-map publication or final image build was performed.

| Package | Server outcome | Browser outcome |
|---|---|---|
| @humanfs/types 0.15.0 | NOT PRESENT | NOT PRESENT |
| esrecurse 4.3.0 | NOT PRESENT | NOT PRESENT |
| natural-compare 1.4.0 | NOT PRESENT | NOT PRESENT |

Outcomes cover the exact installed packages in the captured webpack graphs. No package had a module, incoming request, concatenation parent or emitted chunk. The node server graph contained 421 pre-optimization and 431 final modules; the browser contained 302 and 317. The edge compilation had no modules or chunks. Per-package chunk/hash is inapplicable. [Chunk names, SHA-256 pairs, counts and graph digests](chunk-comparison.json) bind these results to all seven node and all sixteen browser compiler chunks, each matching the corresponding original path and final bytes.

Instrumented build ID: `d-8gSGZGT-XUwLqq5URvm`. The complete builds are distinct. Two browser manifests lie under a different build-ID directory; two server manifests differed by path or bytes. UNVERIFIED for unmatched original artifacts: obtain their original generator inputs or a generation trace matched to their hashes. The static polyfill matched byte-for-byte but was outside these compiler graphs. Whole-artifact attribution for prebuilt or copied code (including vendored fragments and the server launcher) would require upstream module provenance or generator evidence tied to its digest. Keep these limits when making an inventory exclusion.

## Review and private evidence

For a shipped copy, counsel should assess Apache-2.0 licence, attribution and any applicable NOTICE requirements for @humanfs/types; preservation of the collected BSD-2-Clause header and disclaimer for esrecurse; and the applicability of the author-linked MIT copyright and permission text to natural-compare 1.4.0. See the [existing release checklist](../../../RELEASE_CHECKLIST.md). There is no new signed disposition. Commercial release remains BLOCKED.

Private evidence directory on the verification machine: `%TEMP%\astro-s012-graph-1796806369153`. It contains the original npm output files, instrumentation and analysis scripts, production.log, browser.json, nodejs.json, edge.json and emitted.json. These raw files are temporary and excluded from version control and the shipping image. Engineering should retain them in approved private evidence storage for long-term review.
