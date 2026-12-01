# Sprint 0 blockers

| Item | Dependency and evidence needed | Responsible role | Impact |
|---|---|---|---|
| B01 | Supply the corrected PROJECT_UNDERSTANDING.md or identify its location. The v1.2 plan is available. | Project owner | Secondary-document reconciliation |
| B02 | Confirm TC-REF-01 time, place and conventions with source; collect 19 further trusted profiles. | Astronomy lead and tradition advisor | Independent validation, D-02 |
| B03 | Record licensed provider route or validate the alternative; confirm applicable conventions. | Engineering, owner and advisor | S0-06/07 and sprint sign-off |
| B04 | Pin initial balance rounding and confirm birth inputs before date-dependent TC-DASHA-01 assertions. | Astronomy lead and advisor | Exact golden dates |
| B05 | Verify reviewer qualifications, source permissions and assignments; record Appendix L approvals. | Content lead and owner | Content readiness and sprint review |
| B06 | RESOLVED. Local Docker engine started; PostgreSQL and Redis passed live checks. | Local development | Live SQL/Redis smoke checks |

S0-03 increment 1 verification completed using the container Python runtime. B01 (missing secondary report) remains open and does not block backend engineering. The test client emitted one upstream HTTPX deprecation warning; revisit the client dependency during S0-09.

Increment 2 closed the Starlette TestClient warning by replacing the dev-only HTTPX fallback with HTTPX2 2.17.0. The earlier unexplained backend start-timestamp change remains open for investigation. B01 remains open. Neither blocked the Increment 2 checks.

### Owner handoff · 1 December 2026

B02–B05 remain open. Supply privately held source references and a qualified reviewer for TC-REF-01; confirm collection status and ownership for the 19 other D.6 profiles. Record licence evidence, D-02 comparison and advisor decision, initial balance rounding and confirmation of applicable defaults (especially D-01/D-10/D-19). For a leap-day anniversary with no matching day the current domain raises ValueError pending a confirmed date policy.

The content lead needs named qualified independent reviewers, rights decisions and source records for the Appendix L worklist. The templates record zero approvals. B01 remains a secondary-document gap. The historical backend start-timestamp investigation remains open. Hosted CI and production restore/HTTPS checks have no execution evidence here.

S0-07 Increment 2 intake · 1 December: B02 awaits a private source pointer, source edition/software version, permitted-use evidence, reviewer evidence, confirmed date/instant and time zone/offset, place and calculation conventions. D.1 supplies transcribed expected outputs only. The remaining 19 profiles have no supplied or verified intake records. B03 remains open for approved provider/licensing evidence and the advisor decision on D-02. The inferred date is excluded from pass/fail inputs.

TC-REF-01 preview located. B02 now requires the private chart input/settings record, identifiable source provenance, permitted-use confirmation and qualified reviewer evidence. B03 still requires the approved ephemeris/licensing route and advisor decision. One supplied preview is already tracked in Git; owner disposition of the existing copy/history remains open. The private intake directory is ignored for future untracked files.
B02/B03 follow-up: the exact new reference did not resolve to a separate file. The matching output preview is unchanged. An accessible input/settings record, documented permitted use and approved provider route are still required; reviewer evidence remains outstanding.
B02 disposition: original configuration currently unavailable, as confirmed by owner. Reopen source verification only when new primary evidence is available. B03 licensing research can proceed independently; provider approval remains open.

B03 · S0-12 Increment 2. The [assessment](../../decisions/DECISION_REGISTER.md#s0-12-increment-2-deployment-rights-assessment) assigns the operator, title and deployment declaration to the project owner, component rights to counsel, procurement authority to the owner and technical validation design to engineering. B03 remains OPEN. B02 still requires independently supported reference inputs and review.

B03 · S0-12 Increment 3 BLOCKED. Project owner to supply the dated [declaration fields and scenario dispositions](../../decisions/DECISION_REGISTER.md#s0-12-increment-3-owner-declaration-intake). Engineering owns component and delivery evidence; counsel owns route-specific rights review. B02 remains open independently.

B03 follow-up: blank form received. The project owner still owes the dated answers and evidence references listed in the intake.

B03 update: owner identified as proposed operator, signer and claimed server/client rights holder. Owner to supply available ownership and authority evidence references for counsel. Declaration dated 14 January 2027 by the owner. Separate-customer deployments are intended. Counsel to assess title and authority; engineering to inventory components by delivery target. See the [current owner response](../../decisions/DECISION_REGISTER.md#current-owner-response). B02 remains open.

B03 · Increment 4. The [delivery inventory](../../decisions/DECISION_REGISTER.md#s0-12-increment-4-component-and-delivery-inventory) identifies missing owner title/authority references, native delivery mode and customer handoff terms. Engineering owns artifact evidence, counsel owns per-delivery rights review and the owner owns procurement. B03 and independent reference blocker B02 remain OPEN.
