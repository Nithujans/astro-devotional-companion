# Web release-candidate dependency trace · 9 December 2026

Local Linux production image built from a clean Git tree at `e868059a21ca86aca9a498401cc5a4c2650067db` (local main was one commit ahead of origin/main). The repository Dockerfile ran Next.js 16.4.6 with webpack and copied standalone, static and public output to its runtime stage. The final stage reused the same compiled build layer. This evidence is scoped to Next build ID `DwssYqvZSnXQIzDzdDt5u`.

| Exact package | Build-stage evidence | Standalone server | Browser chunks |
|---|---|---|---|
| @humanfs/types 0.15.0 | Installed dev input of @humanfs/core and @humanfs/node. Its type entry is the sole code file; ordinary TypeScript transpilation emits a comment and an empty module. | Package files NOT FOUND. No executable implementation in the type entry. Retention of metadata or an empty module in a bundle UNVERIFIED. | No package marker or source file found. Empty-module/metadata retention UNVERIFIED. |
| esrecurse 4.3.0 | Installed dev input of eslint-scope. | Package files NOT FOUND; bundled implementation UNVERIFIED. | No direct match in any chunk; bundled implementation UNVERIFIED. |
| natural-compare 1.4.0 | Installed dev input of ESLint and @typescript-eslint/eslint-plugin. | Package files NOT FOUND; bundled implementation UNVERIFIED. | No direct match in any chunk; bundled implementation UNVERIFIED. |

[Build evidence](build-evidence.json) records installed versions, lock integrity, dependency parents, source hashes and six Next output-file traces. None of the six referenced a target package path. [Artifact evidence](artifact-evidence.json) lists individual SHA-256 values for server bundles and browser files. The scan covered 2,059 standalone server entries and 22 static/public entries, including 17 browser JavaScript chunks and two generated JS manifests. No target package directory, byte-identical code file or literal package name was found in either scope. Neither scope supplied a source map. Output-file traces identify runtime files; they cannot attribute code concatenated or transformed inside a webpack bundle.

| Identity | SHA-256 |
|---|---|
| Local runtime Docker image (inspect) | `163724986dd04e575ae5c5324fdffc0f10364799f4c3c7bf21564181d44f3879` |
| Standalone server file-tree inventory | `5d8e5e84d8ce9b005581b9543b301053890b4c1eb4ed63c573820818a1d2d4eb` |
| Browser static/public file-tree inventory | `510ed49c3c14668f3c59df04b70bdfbb0f0038371f38067047262aef5309d1ae` |

Tree hashes cover sorted relative paths paired with file SHA-256 or symlink target as implemented in [trace.cjs](trace.cjs). Engineering needs private server and browser module-to-chunk graphs or equivalent complete provenance, resolving each exact package through retained, concatenated, aliased and eliminated modules and matching the emitted hashes. A new build with different hashes requires its own trace. Any build instrumentation requires owner authorization. The three packages remain pending final artifact disposition. Engineering retains the collected esrecurse header if applicable; the owner and counsel handle the existing @humanfs/types and natural-compare questions if the release trace warrants it. Commercial release remains blocked.

## Reproduce in PowerShell

From the repository root, export the recorded commit's apps/web tree into a fresh temporary directory with `git -c core.autocrlf=false archive -o <temporary-tar> e868059a21ca86aca9a498401cc5a4c2650067db:apps/web`. Extract the tar into a separate empty directory and set $context to that directory.

```powershell
docker build --target build -t astro-trace-build:e868059 $context
docker build -t astro-trace-web:e868059 $context
$d = (Resolve-Path docs/compliance/evidence/web-deps-e868059).Path
$m = "type=bind,source=$d/trace.cjs,target=/tmp/trace.cjs,readonly"
$b = Join-Path $env:TEMP 'astro-web-build-evidence.json'
docker run --rm --network none -e NODE_PATH=/web/node_modules --mount $m astro-trace-build:e868059 node /tmp/trace.cjs build > $b
docker run --rm --network none --mount $m --mount "type=bind,source=$b,target=/tmp/build-evidence.json,readonly" astro-trace-web:e868059 node /tmp/trace.cjs runtime
docker image inspect astro-trace-web:e868059 --format '{{.Id}} {{json .RepoDigests}}'
```
