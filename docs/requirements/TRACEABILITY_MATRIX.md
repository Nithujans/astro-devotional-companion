# Sprint 0 requirements traceability

| Task | Governing source | Evidence |
|---|---|---|
| S0-01 | §§3–6, M30/M31, Appendix L | Repository guides, diagrams, module map, risks and ADR-0001 |
| S0-02 | §3.3, M31 | PostgreSQL, Redis and locked backend verified; frontend service pending |
| S0-03 | §3.3, M26/M31 | Health and API error contracts verified under M26/M30/M31. See docs/api/ERROR_HANDLING.md and S0-03 Increment 2 test evidence. CORS/security middleware pending. |
| S0-04 | D-19, M32 | Build accessible Next.js shell and test locale selection and error handling |
| S0-05 | §3.3, M31 | Test upgrade and downgrade; distinguish proposed and implemented schema |
| S0-06 | FR-03.15, M03/M05/M06, D-02/D-07 | Exercise integer operations and duration mathematics independently of providers |
| S0-07 | M30, Appendix D | Exercise boundaries and known TC-DASHA-01 inputs; track 20 trusted profiles |
| S0-08 | R1/R2/R5/R7, M09–M12 | Intake checklist exists; version, integrity and reviewer templates pending |
| S0-09 | M25/M26/M30 | Run unit, integration, golden and E2E suites, lint, types and security scans |
| S0-10 | M26/M30/M31 | Validate backend, web, migration and scanning jobs |
| S0-11 | R8, M25/M26/M31 | Document and review threats, data classes, access, recovery and log controls |
| S0-12 | §§4/6, Appendix L | Decision register exists; reference, licensing and owner approvals outstanding |

S0-03 Increment 3 exercises FR-26.13 response headers and supports FR-26.7 through restrictive browser access defaults. M30/M31 evidence is in the sprint test log. FR-26.1 HTTPS/HSTS still requires deployment-specific verification.
