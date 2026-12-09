# Shipped browser manifests · 9 December 2026

Candidate commit `e868059a21ca86aca9a498401cc5a4c2650067db`; Next.js 16.4.6. Each filename below was found at `.next/static/<build-id>/<filename>`. Candidate build ID: `DwssYqvZSnXQIzDzdDt5u`. Private instrumented build ID: `d-8gSGZGT-XUwLqq5URvm`. Both basenames are identical across the builds. The directory component differs.

| File | Shipped candidate SHA-256 | Instrumented SHA-256 | Content disposition |
|---|---|---|---|
| _ssgManifest.js | `678f6ce2cb80b1fe72fc67e7412be6e2ab6ada083111b64f7c40d35e3cba5e00` | `678f6ce2cb80b1fe72fc67e7412be6e2ab6ada083111b64f7c40d35e3cba5e00` | Path-only difference. The shipped 80-byte file initializes an empty SSG page set and calls the optional callback. No differing bytes to replay. |
| _buildManifest.js | `9b561775ece55e19d96292b69ee610e6fef63654b6e08e4514611bc84cc80057` | `90cfafd5e347406ab71c7eeed87a824b18e8c447ec9a3c691c3221ccde3260d3` | Path and bytes differ. Generator replay matched the shipped 478-byte file byte-for-byte and the independently recorded instrumented hash (477-byte replay). |

**Evidence.** Re-read both shipped files in the read-only candidate image. Compared them with the [candidate inventory](artifact-evidence.json); checked both instrumented paths against the private emitted.json and [saved comparison](private-build-summary/chunk-comparison.json). Instrumented comparisons use the original digest capture. The private build's raw JavaScript was not needed to reproduce its digest.

**Cause of the content difference.** The builder's recorded app paths normalize to four static routes; its rewrites are empty. The published createClientRouterFilter helper computes NaN for the hash count of a dynamic Bloom filter with zero items and zero bits. Passing the filters through JSON serialization converts that field to null. Using the candidate's build-manifest.json, routes-manifest.json, required-server-files.json and server/app-paths-manifest.json, generateClientManifest and the installed SWC production client minifier reproduced the candidate digest with JSON-round-tripped filters and the instrumented digest with the in-memory filters. The build ID selects the path; it was not supplied to the content generator. Next's default webpack-worker selection changes when a custom webpack hook is present. The replay establishes the sufficient input difference; the exact historical process boundary that converted the value was not independently traced.

**Scope.** These two shipped files contain routing metadata and callbacks. Their content is accounted for without embedding an implementation of @humanfs/types 0.15.0, esrecurse 4.3.0 or natural-compare 1.4.0. This finding applies only to these file hashes. Commercial release remains BLOCKED.

## Reproduce

Run from the checkout in PowerShell. The [replay script](replay-browser-manifests.cjs) reads recorded inputs and emits JavaScript for comparison without executing the emitted manifests.

```powershell
$d=(Resolve-Path docs/compliance/evidence/web-deps-e868059).Path
docker run --rm --network none --read-only astro-trace-web:e868059 sh -ec 'd=.next/static/$(cat .next/BUILD_ID); sha256sum "$d/_buildManifest.js" "$d/_ssgManifest.js"; wc -c "$d"/*.js'
docker run --rm --network none --read-only --mount "type=bind,source=$d/replay-browser-manifests.cjs,target=/web/replay.cjs,readonly" --mount "type=bind,source=$d/private-build-summary,target=/proof,readonly" astro-trace-build:e868059 node /web/replay.cjs
```
