# Generated server manifests · 9 December 2026

Candidate `e868059a21ca86aca9a498401cc5a4c2650067db`, Next.js 16.4.6, runtime image ID `sha256:163724986dd04e575ae5c5324fdffc0f10364799f4c3c7bf21564181d44f3879`. The [earlier comparison](private-build-summary/chunk-comparison.json) compared the packaged candidate against the instrumented build directory. Rechecking the original builder and runtime separately resolves both discrepancies.

| File under .next/server | Candidate build output and replay SHA-256 | Standalone and final runtime |
|---|---|---|
| middleware-build-manifest.js | 449 bytes · `12d99fb1d319dea2aa57c2493b2058a2f96016b82601f0c2a56e4798ad8c8a35` | Present; byte-matched in standalone and digest verified independently in runtime. Listed in required-server-files.json. |
| interception-route-rewrite-manifest.js | 48 bytes · `fc5133e40acf09e6517b073ddd7b5c0c218d09938848902210f2cc13f08e1c81` | Absent from standalone, required-server-files.json and final runtime at that path. No shipped-file digest applies. Original and instrumented builder hashes agree. |

## Generator and input evidence

The cached [published Next archive](https://registry.npmjs.org/next/-/next-16.4.6.tgz) passed its locked SHA-512 check. The installed builder's build-manifest-plugin, build-manifest-plugin-utils, middleware-plugin, is-interception-route-rewrite, webpack minifier plugin and build/index.js matched the respective archive members by SHA-256.

- **Middleware build manifest.** The BuildManifestPlugin emits the recorded asset map as JSON and calls createEdgeRuntimeManifest for the server-side JavaScript representation. Replayed that helper using .next/build-manifest.json (SHA-256 `2063c3096572d9ad4ed91e6bb06f735d146e1796100d55438ca5114917f1ecdf`) and the installed Next SWC minifier with the production plugin options. The output matched every byte. Substituting the instrumented build ID for the candidate ID only in the two lowPriorityFiles paths reproduced the earlier instrumented SHA-256 `a3679825115a249915907126b526f452824243ce565b3d48814a16847a2edf08`.
- **Interception-route rewrite manifest.** The webpack MiddlewarePlugin filters beforeFiles with isInterceptionRouteRewrite and serializes the result twice into a global assignment. The candidate .next/routes-manifest.json (SHA-256 `25c3dd431beb8b534953c38d5cbeac9603e92ab150f1cfaac9e69ee05d195a9b`) contained zero beforeFiles entries. The published predicate, serialization expression and production minifier reproduced the complete assignment including its semicolon. The earlier comparison's null original entry reflected runtime packaging.

**Scope.** These two files are accounted for as generated metadata. Neither embeds an implementation of the three reviewed lint packages. The middleware manifest identifies other files by path; attribution of their contents depends on their own evidence. The replay establishes byte equivalence from recorded inputs; it does not establish the provenance of every referenced dependency or independently observe the historical compiler hook execution. Commercial release remains BLOCKED.

## Repeat the checks

From the repository root, run the [replay](replay-server-manifests.cjs) against the existing images. Read-only mode and disabled networking keep the candidate immutable.

```powershell
$f=(Resolve-Path docs/compliance/evidence/web-deps-e868059/replay-server-manifests.cjs).Path
docker run --rm --network none --read-only --mount "type=bind,source=$f,target=/web/replay.cjs,readonly" astro-trace-build:e868059 node /web/replay.cjs
docker run --rm --network none --read-only astro-trace-web:e868059 sh -ec 'cd /web/.next/server; sha256sum middleware-build-manifest.js; test ! -e interception-route-rewrite-manifest.js'
```
