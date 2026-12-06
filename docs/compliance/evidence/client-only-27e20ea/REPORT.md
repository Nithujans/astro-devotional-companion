# Production web trace, 6 December 2026

Commit 27e20ea3dcc351cc5a6e53988c4e89c27fe6e403. Initial git status --porcelain produced no output. The only subsequent repo writes were this evidence directory. Docker reused the production webpack build layer. image.txt identifies the local release. The independent Windows build logs are supplementary and do not identify the Docker artifact.

Direct dependency/import literal in tracked web source and package.json: NOT FOUND (git grep exit 1, no stdout). npm explain: FOUND via Next and styled-jsx (image-explain.txt). Standalone server package: FOUND, with both files in two NFT traces and the release image. Attribution to any individual server JS bundle is UNVERIFIED.

Browser: UNVERIFIED for each of the 17 chunks in chunks.json. runtime.txt lists these and the two generated browser manifest scripts with release-image hashes. No adjacent source maps or webpack stats were available. Searching the client-reference manifests for the literal package name returned exit 1 and no stdout. These manifests describe client boundaries, not a complete dependency graph. A zero-byte module cannot be identified from emitted bytes. No build instrumentation or publication. A private client webpack module/reason/chunk graph including concatenated, orphaned, aliased and eliminated modules, matched to the release chunk hashes, would settle inclusion or exclusion. Counsel PENDING.

## Rerun from repository root (PowerShell)
