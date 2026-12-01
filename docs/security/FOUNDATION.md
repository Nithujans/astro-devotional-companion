# Sprint 0 security and privacy design

| Boundary or threat | Development control | Before real data |
|---|---|---|
| Browser to API, cross-origin disclosure | Loopback ports, exact origin allowlist, credentials off, CSP and safe errors | Review origins and proxy trust, require HTTPS/HSTS |
| Database access and backup disclosure | Local example data only, private service names, environment settings | Isolate networks and environments; encrypt storage and backups, confirm D-15 location |
| Content tampering or self-approval | Source and review records have separate roles and integrity hashes | Enforce reviewer separation, immutable versions, restricted rights and audited publishing |
| Request and dependency logs | Fixed event codes, UUID, route template, no body/query/credential values | Restrict log access, agree retention and verify deletion paths |
| Build compromise | Locked app dependencies, lint, tests and dependency/secret checks | Review CI permissions, scan findings and upgrades before release |

Public data includes approved public metadata. Internal data includes CI evidence and operational IDs. Restricted data includes birth details, consent, private source files, reviewer contracts, permission records and credentials. Use synthetic fixtures in all foundation checks. Use local ignored environment files for development and separate secret managers for staging/production. Rotate exposed secrets. CI needs read-only source access for checks.

Future access roles: owner may export/delete own account, researcher submits, independent reviewer approves, separate publisher releases, administrators use least privilege and audited actions. Security reviews privilege changes. Before intake verify purpose, minimization, consent, age restrictions, access, export, deletion, retention and processor agreements. Counsel must confirm D-14, D-15, DPDP requirements and M35 wording. No legal sign-off is recorded.

M31 proposes daily full and hourly incremental backups and quarterly restore rehearsals. Restore into an isolated environment, verify revision, row counts, integrity and access before switching traffic. Record measured time and recoverable point; RTO/RPO examples require owner sign-off. Production recovery has not been rehearsed.

Review dependency scan results on changes and periodically, prioritize affected paths and record mitigation or a dated exception with an owner. Report privately via SECURITY.md.
