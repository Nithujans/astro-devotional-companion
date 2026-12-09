# Copied browser polyfill · 9 December 2026

**Artifact origin VERIFIED.** For candidate commit `e868059a21ca86aca9a498401cc5a4c2650067db`, all three files below are 112,594 bytes and have SHA-256 `0973c1d64c88adc8e3c950410cb58b288f72118d5965b78049438deb8f2f9683`. The digest is calculated over the uncompressed JavaScript. The two npm archive integrity checks use SHA-512 over the compressed tarballs.

| Source | Member or image path | Archive integrity evidence |
|---|---|---|
| Candidate runtime image `astro-trace-web:e868059` | `/web/.next/static/chunks/polyfills-42372ed130431b0a.js` | Re-read with `docker run --rm --network none astro-trace-web:e868059 sha256sum .next/static/chunks/polyfills-42372ed130431b0a.js`. Matches [candidate inventory](artifact-evidence.json). |
| [next@16.4.6 official archive](https://registry.npmjs.org/next/-/next-16.4.6.tgz) | `package/dist/build/polyfills/polyfill-nomodule.js` | Downloaded archive SHA-512 matched the [candidate web lockfile](../../../../apps/web/package-lock.json) integrity `sha512-QZJiYhaZLJMo2KpkQGQIwvmd79WVsAWeYIU554a8d7zArS3si/IRy3lBNV/rtYhE70oLwdLYhPAXLPx8HwcwtA==`. |
| [@next/polyfill-nomodule@16.4.6 official archive](https://registry.npmjs.org/@next/polyfill-nomodule/-/polyfill-nomodule-16.4.6.tgz) | `package/dist/polyfill-nomodule.js` | Downloaded archive SHA-512 matched the [registry release record](https://registry.npmjs.org/@next%2fpolyfill-nomodule/16.4.6) integrity `sha512-vdua1udMYZzH3CporrYyZYrLk69ROxFIZXMJSptR+VjFOF1hyqbWJQay2dFAJw4KFyE+VUsRs7p/2mwqAFE7HA==`. |

The [Next.js v16.4.6 taskfile](https://raw.githubusercontent.com/vercel/next.js/v16.4.6/packages/next/taskfile.js) copies the polyfill package entry to dist/build/polyfills. The downloaded Next archive's dist/build/webpack-config.js lines 1757–1764 select that file with the client CopyFilePlugin, a hashed filename and minimize=false.

**Source and build evidence.** The polyfill archive's src/index.js and the [tagged entry source](https://raw.githubusercontent.com/vercel/next.js/v16.4.6/packages/next-polyfill-nomodule/src/index.js) both hash to `bd34b00e710c1de8a995d4a76d7486e05cccd5c39bd4d015ea4406f539bbb60c`. Its imports are core-js features, whatwg-fetch and object-assign. The [tagged build manifest](https://raw.githubusercontent.com/vercel/next.js/v16.4.6/packages/next-polyfill-nomodule/package.json) pins core-js 3.38.1, whatwg-fetch 3.0.0, object-assign 4.1.1 and the build tool microbundle 0.15.0. The three imported releases declare no runtime, optional or peer dependencies in their [core-js](https://registry.npmjs.org/core-js/3.38.1), [whatwg-fetch](https://registry.npmjs.org/whatwg-fetch/3.0.0) and [object-assign](https://registry.npmjs.org/object-assign/4.1.1) registry records.

| Exact package | Entry import or declared path from those three runtime inputs | Attribution inside the compiled polyfill |
|---|---|---|
| @humanfs/types 0.15.0 | None found | UNVERIFIED |
| esrecurse 4.3.0 | None found | UNVERIFIED |
| natural-compare 1.4.0 | None found | UNVERIFIED |

The archive includes the source, compiled file, package manifest and .turbo/turbo-build.log. Its build log records microbundle producing an IIFE with `--external none --no-sourcemap`. It supplies no per-module output inventory. Build tooling, injected helpers and vendored fragments cannot be attributed solely from entry imports. To close this residual question, engineering needs an upstream module/inputs manifest tied to this digest, or a reproducible upstream build with per-module provenance and an identical output hash. The prior webpack exclusions retain their original scope; commercial release remains BLOCKED.

Verification used HTTPS downloads, SHA-512 archive checks, tar member inspection, Get-FileHash SHA-256, and the read-only runtime-image digest check above. A recursive GitHub tree download was incomplete and was discarded as evidence; the tagged files were retrieved individually. No upstream build or release deployment was performed.
