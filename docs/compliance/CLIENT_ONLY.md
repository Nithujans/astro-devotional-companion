# client-only 0.0.1: rights and delivery

6 December 2026. The version-specific npm record and package.json in the integrity-verified archive both declare MIT. The tarball contains only package.json, an empty default index.js and a 144-byte error.js for react-server resolution. None supplies a copyright line or licence body. Repository, gitHead and author are absent from the registry record. The React homepage and React issue tracker establish project references; neither identifies the copyright owner of these exact files. The React module-conventions RFC explains the marker convention. No neighbouring React or Next.js licence was substituted. [Registry](https://registry.npmjs.org/client-only/0.0.1) · [Exact archive](https://registry.npmjs.org/client-only/-/client-only-0.0.1.tgz) · [React RFC 227](https://github.com/reactjs/rfcs/blob/main/text/0227-server-module-conventions.md)

| Observed boundary | Result |
|---|---|
| Cached standalone web server | Read the local image by immutable ID, offline. Under /web/node_modules/client-only, package.json (467 bytes) and index.js (0 bytes) matched the archive byte-for-byte. The archive's error.js was absent at that path. Record the two files in any assessment of delivering this image to customers. |
| Browser-deliverable static JS | Inspected all 19 .js files under /web/.next/static, including manifests. Case-insensitive scans found no package name, package path or either distinctive error-message fragment. No .map file was present in that static tree. The empty default module has no distinctive bytes. Browser inclusion or elimination of the marker cannot be established conclusively from this build. |
| Commercial release | This is a cached development image, not a verified final release artifact. For a final web build, preserve a private module-to-chunk report or equivalent bundler trace and bind it to the release image digest. |

[Image ID, archive integrity, file hashes and search results](client-only-evidence.json). The lockfile and the npm registry agreed on the archive SHA-512 before extraction. The original data and application dependencies were unchanged.

**Counsel decision needed.** Does the version-specific MIT declaration and the limited content actually delivered suffice for ASTRO's hosted service or a separately distributed server image? If a fuller notice is required, obtain package-specific holder/notice wording or an attributable confirmation from the publisher. Decide browser notice treatment once the final chunk trace is available. Keep the entry open until a supported disposition is recorded. Existing project-owner approval stands.

## Owner disposition, 6 December 2026

Nithujan confirms hosted-only delivery. ASTRO operates the backend, ephemeris data and server images. Customers receive access and web/mobile client code on their devices. They receive no server image, source distribution or data files. The earlier server-image distribution scenario is hypothetical.

Retain client-only as a transitive dependency of styled-jsx 5.1.6. Application sources and manifests yielded no direct reference. Any future direct-dependency removal requires passing production build and tests without it and written owner approval after review of the command output.

Nithujan owns the delivery declaration, dependency decision, notice approval and counsel follow-up. As developer, Nithujan owns the notice implementation and final browser trace. Browser inclusion remains UNVERIFIED. Counsel is PENDING with no decision, date, name or written evidence. The following owner-approved factual wording changes only if required by written counsel disposition.
> client-only 0.0.1, declared MIT in the npm registry record and package.json. The publisher supplied no copyright holder or licence text.

## Counsel disposition

6 December 2026. Evidence supplied by the owner: email reply from Tamizharasu concerning client-only 0.0.1. This supersedes the pending counsel status above. Counsel sees no restriction on the described hosted use and recommends the following notice without adding a copyright line:

> client-only 0.0.1, declared MIT, no copyright holder stated by the publisher

Counsel considers the same entry sufficient if the package reaches the browser and requests the trace if it reveals anything unexpected. Browser inclusion remains UNVERIFIED. The owner must return to counsel for review before delivering server images or source to customers. The missing publisher text remains an archive fact. This disposition covers this package and the supplied facts only.
