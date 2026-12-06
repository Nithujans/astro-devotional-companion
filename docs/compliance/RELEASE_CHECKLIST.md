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
