# Commercial release checklist

- [ ] Release engineering pins the release commit, image digests, web chunk maps, Android AAB/APK and iOS IPA. Reconcile actual contents with the source and npm SBOMs, including OS packages, native toolchains, Pods, Gradle, bundled libraries, fonts, icons and other data.
- [ ] Engineering and counsel resolve unknown SPDX identifiers, missing texts, compound/alternative licences, linked binaries and source availability. Review upstream and archive scope before choosing a licence branch. Record accountable role, date, product scenario, evidence and conditions.
- [ ] Review Apache copyright and NOTICE files for applicability and modification notices. Preserve attribution and licence text in the distributed product. Review MPL covered-file changes and the source delivery mechanism for each shipped platform.
- [ ] Counsel reviews sharp/libvips and NumPy native library terms, Redis terms and infrastructure delivery. Separate hosted results, browser downloads, mobile binaries and any future customer copies.
- [ ] Data owner records exact DE440s source and byte identity, embedded comments, any modifications, IERS/USNO rights and snapshot versions. Verify actual proposed deployment data. Keep provider approval and astronomical validation separate.
- [ ] Content owner supplies provenance and permitted use for each first-party or sourced asset. Confirm no private data in customer bundles.
- [ ] Web/PWA — follow the [notice integration plan](ARCHITECTURE_FINDINGS.md#notice-delivery-work). From the deployed layout, open the notices and verify every reviewed licence and attribution link, including cached access if offline delivery is supported.
- [ ] Android — open Legal from the installed release-equivalent app in airplane mode and verify the notices against the AAB/APK dependency and asset trace.
- [ ] iOS — repeat the offline Legal-screen check on the installed release-equivalent app using the IPA and resolved Pods as evidence. Record the build identifier and result for each platform.
- [ ] Re-run inventory, SBOM and policy checks. Attach final binary SBOMs and reviewer dispositions. Obtain dated legal review before commercial distribution.
- [x] Project-owner approval for commercial distribution recorded on 6 December 2026. Evidence: the owner explicitly granted this approval in the audit chat. Outstanding compliance conditions are listed above.

Current disposition: BLOCKED. A successful engineering build does not complete any approval item.


## Run 37 archive reconciliation · 9 December 2026

[Hosted eligibility gate](https://github.com/Nithujans/astro-devotional-companion/actions/runs/48253956641/job/148130945048) — **BLOCKED**. The gate counted 15 npm archive identities after the earlier exact-release recoveries. Later evidence lives under [legal-texts](legal-texts/REPORT.md). The gate reads its archive, upstream and triage indexes. A separately preserved text or counsel email does not automatically clear that count. The [inventory](RELEASE_INVENTORY.csv) supplies build-input and shipping classifications. Final artifact hashes and traces are needed to establish what reaches users.

| Package and recorded scope | Evidence already held | Remaining evidence and accountable role |
|---|---|---|
| client-only 0.0.1 · hosted web server confirmed; browser unresolved | [Server and browser trace](evidence/client-only-27e20ea/REPORT.md); [6 December counsel disposition](CLIENT_ONLY.md#counsel-disposition); wording present in [notices](THIRD_PARTY_NOTICES.md). | Engineering (Nithujan): match a private client module graph to final browser chunk hashes and verify the reviewed notice is accessible in the delivered UI. Owner refers unexpected trace results or changed server-image/source delivery to counsel. Existing hosted-use decision stands. |
| @next/swc-* 16.4.6 · eight optional web compiler binaries: darwin-arm64, darwin-x64, linux-arm64-gnu, linux-arm64-musl, linux-x64-gnu, linux-x64-musl, win32-arm64-msvc, win32-x64-msvc | [Shared platform and publishing evidence](legal-texts/upstream-followup/@next-swc-darwin-arm64.json); [tagged repository MIT text](legal-texts/upstream-followup/next-swc-16.4.6-license.md). | Build engineering: identify installed variants per target and trace each to the build stage, final image or delivered client with an artifact digest. For a retained binary, collect its linked-library inventory and bundled notices. Counsel reviews any uncovered binary obligations; engineering delivers applicable notices. |
| @humanfs/types 0.15.0 · web development | Apache-2.0 declaration; [release investigation](legal-texts/upstream-followup/@humanfs-types.json) found no attributable text. | Web engineering: document exclusion from final production artifacts. If included or material to review, owner obtains publisher confirmation of release-specific text and attribution; counsel resolves any remaining gap. |
| esrecurse 4.3.0 · web development | [Exact archive record](legal-texts/npm/esrecurse@4.3.0/record.json): complete BSD-2-Clause header in esrecurse.js. | Web engineering: trace exclusion or retain the collected header in notices for shipped copies. No publisher-text request outstanding. |
| natural-compare 1.4.0 · web development | [Follow-up evidence](legal-texts/upstream-followup/natural-compare.json) includes the author-linked MIT text; its URL is unversioned and the tagged manifest names natural-compare-lite. | Web engineering: establish final inclusion or exclusion. If shipped, counsel assesses applicability to the exact npm identity and engineering retains the applicable attribution. |
| jimp-compact 0.16.1 · mobile build input | MIT declaration; [upstream record](legal-texts/upstream-followup/jimp-compact.json) links Jimp but supplies no package-specific text. | Mobile engineering: trace the module and bundled code in Android and iOS separately. For retained code or unresolved scope, owner seeks publisher confirmation covering this release and bundled attribution; counsel reviews remaining gaps. |
| structured-headers 0.4.1 · mobile build input | Exact manifest and MIT declaration matched; [source record](legal-texts/upstream-followup/structured-headers.json) found no release text. | Mobile engineering: trace both release bundles. If inclusion or review requires terms, owner seeks exact text and attribution from the publisher; counsel assesses unresolved scope. |
| stream-buffers 2.2.0 · mobile build input | [Exact archive record](legal-texts/npm/stream-buffers@2.2.0/record.json): package/UNLICENSE recovered. | Mobile engineering: trace Android and iOS separately and reconcile the collected text with notices for any retained copy. No additional text retrieval needed. |

Engineering should attach release identifiers, artifact hashes, trace paths and matched inventory review keys. For distributed components, verify notices in the actual web, Android or iOS client. For exclusions, retain the build-to-release evidence for human review. The owner coordinates publisher requests and counsel follow-up. Preserve the recorded owner approval and package-specific counsel disposition. Release eligibility also depends on the other independent checklist items above.

9 December 2026 · S0-12 [web candidate trace](evidence/web-deps-e868059/REPORT.md). Three dev dependencies confirmed at build time. Standalone package files absent; bundled retention remains unverified in the server and browser. Commercial release remains blocked.

9 December 2026 · S0-12 [private webpack trace summary](evidence/web-deps-e868059/private-build-summary/REPORT.md): three exact lint-tool packages absent from the node and browser compiler graphs. All 23 compiler JS chunks matched the original candidate. Unmatched generated artifacts remain unverified. Commercial release remains blocked.

### Inventory dispositions for webpack-built code · 9 December 2026

Candidate `e868059a21ca86aca9a498401cc5a4c2650067db`, build ID `DwssYqvZSnXQIzDzdDt5u`. Each row maps to one exact [inventory identity](RELEASE_INVENTORY.csv). Engineering checked the empty module-hit lists and matched every chunk path and SHA-256 in the [compiler comparison](evidence/web-deps-e868059/private-build-summary/chunk-comparison.json) against the [original candidate inventory](evidence/web-deps-e868059/artifact-evidence.json).

| Inventory component | Version | Webpack server code (7 chunks) | Webpack browser code (16 chunks) | Other artifacts lacking provenance |
|---|---|---|---|---|
| @humanfs/types | 0.15.0 | VERIFIED EXCLUDED | VERIFIED EXCLUDED | UNVERIFIED |
| esrecurse | 4.3.0 | VERIFIED EXCLUDED | VERIFIED EXCLUDED | UNVERIFIED |
| natural-compare | 1.4.0 | VERIFIED EXCLUDED | VERIFIED EXCLUDED | UNVERIFIED |

UNVERIFIED covers the copied polyfill, server launcher, prebuilt or vendored fragments, and generated files outside graph coverage wherever provenance is missing. This includes the browser manifests under different build IDs and the two server manifests with differing paths or bytes. A matching file digest alone cannot identify the sources of a copied file. Engineering needs generator inputs or upstream provenance tied to the original artifact digest to close those entries. Whole-release inventory status for all three remains PENDING rights and artifact reconciliation. Commercial release remains BLOCKED.

9 December 2026 · S0-12 [copied polyfill evidence](evidence/web-deps-e868059/POLYFILL.md). Runtime bytes match both exact upstream npm archive members. The three lint packages have no identified source import or declared runtime dependency path; embedded-code attribution remains UNVERIFIED. Release gate active.

9 December 2026 · S0-12 [polyfill reproduction](evidence/web-deps-e868059/POLYFILL.md). Both upstream-source builds matched the candidate chunk SHA-256. All three tooling packages are VERIFIED EXCLUDED as modules of this polyfill. Other unresolved artifact dispositions and the commercial release gate remain open.

9 December 2026 · S0-12 [launcher provenance](evidence/web-deps-e868059/LAUNCHER.md). The upstream Next.js 16.4.6 generator and candidate config reproduced all 7,878 bytes of server.js. Runtime dependency attribution remains separately scoped. Release gate active.

9 December 2026 · S0-12 [server manifest replay](evidence/web-deps-e868059/SERVER_MANIFESTS.md). Both candidate build outputs reproduced byte-for-byte. The runtime ships the middleware build manifest; the interception rewrite manifest is build-only at the traced path. Commercial release gate active.

9 December 2026 · S0-12 [browser manifest verification](evidence/web-deps-e868059/BROWSER_MANIFESTS.md). Shipped SSG bytes matched across build-ID directories; build manifest generator replay reproduced both distinct digests. Release gate active.
