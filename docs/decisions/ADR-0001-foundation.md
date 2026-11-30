# ADR-0001 · Local development dependencies

30 November 2026 · Adopted for Batch A local development · §3.3, M31

Run PostgreSQL 16 and Redis 7 with Docker Compose. Bind ports to loopback, use service health checks and keep PostgreSQL data in a named volume. An ignored .env supplies local configuration. Major-version image tags permit patch updates; exact image digests can be selected when CI is established.

This keeps local setup independent of cloud hosting, D-15 residency and ephemeris procurement. Native applications and production deployment remain later decisions.

The cross-platform setup entry point uses the Node standard library, already required by the planned Next.js client. It performs exclusive first-use creation of .env and delegates validation to Compose.
