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
