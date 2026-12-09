# Standalone server launcher · 9 December 2026

**VERIFIED:** candidate commit `e868059a21ca86aca9a498401cc5a4c2650067db`. The runtime image's `/web/server.js`, the builder's `.next/standalone/server.js` and the regenerated launcher all have 7,878 bytes and SHA-256 `61a730c001c6bb20ef1ebf682ae2d5a5a6267b37eaeffabe8761204218c6a03a`. The runtime digest also matches the [recorded artifact inventory](artifact-evidence.json). [Dockerfile](../../../../apps/web/Dockerfile) copies the standalone output into /web. Runtime image ID: `sha256:163724986dd04e575ae5c5324fdffc0f10364799f4c3c7bf21564181d44f3879`.

## Attribution by byte range

| Byte offsets (zero-based, inclusive) | Finding |
|---|---|
| 0–547 | Next's launcher template, ES-module branch selected by the candidate package.json. Sets up Node imports, working directory, production mode, port, hostname and keep-alive input, and introduces nextConfig. |
| 548–7375 | JSON serialization of the candidate's required-server-files.json config with the generator's relative distDir override (`./.next`). Exact 6,828-byte match; SHA-256 `354240bd4d063f60cf80cb7f3e59e0a19ed840529375ee5f671e60cfad38f23a`. This establishes the immediate source of the data. Individual config values may come from framework defaults, normalization or project settings; their individual authorship is UNVERIFIED. |
| 7376–7877 | Next's launcher template exports the serialized config to the process environment, loads Next and start-server, validates keep-alive, invokes startServer and handles errors. |

The [published npm archive](https://registry.npmjs.org/next/-/next-16.4.6.tgz) matched the SHA-512 integrity in the [web lockfile](../../../../apps/web/package-lock.json). Two archive members independently matched the installed builder files by SHA-256:

- `dist/build/index.js`: `703b238e7059508ee0a952c5de4242e02affcae8ab2a14b2bbb04c2398779a2d`. In writeStandaloneDirectory it supplies requiredServerFiles.config to copyTracedFiles.
- `dist/build/utils.js`: `5fd190db661ac661673b75839156a52657b9ae64b790ad253ee8197a209683c2`. Lines 1016–1032 select the module branch and normalize distDir. Lines 1187–1234 write the template and serialized config.

Builder inputs: `.next/required-server-files.json` SHA-256 `26b4aa0057555b65e92bc3de84c5e4f4a14ceef72d65416d465167ff87338add`, `package.json` SHA-256 `869ad139393bbe651d31126b43a19ba194b392540b10664365b5d545a84cbca6` (type module) and `next.config.mjs` SHA-256 `18fe889e0afeb32787eb1a55a65381708c1669602b0dadbab6b304b2e0745bbb` (standalone output).

## Verification and limits

The [replay](replay-launcher.cjs) ran the installed generator in a read-only, network-disabled builder container with writable temporary storage. It supplied the recorded config and package.json to an isolated directory with the same relative distDir. Empty trace lists isolated launcher generation from sibling file copying. The script asserted byte equality before measuring each region. From the repository root in PowerShell:

```powershell
$f=(Resolve-Path docs/compliance/evidence/web-deps-e868059/replay-launcher.cjs).Path
docker run --rm --network none --read-only --tmpfs /tmp --mount "type=bind,source=$f,target=/web/replay-launcher.cjs,readonly" astro-trace-build:e868059 node /web/replay-launcher.cjs
docker run --rm --network none astro-trace-web:e868059 sha256sum /web/server.js
```

For @humanfs/types 0.15.0, esrecurse 4.3.0 and natural-compare 1.4.0, all launcher instructions are accounted for by the published template. The remaining bytes are configuration data. None of the three appears as a launcher import or a named config reference. Code loaded through require('next') or start-server and other copied/generated files need their own provenance; their transitive attribution is UNVERIFIED by this test. Commercial release remains BLOCKED.
