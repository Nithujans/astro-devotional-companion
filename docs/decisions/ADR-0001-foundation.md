# ADR-0001 · Local development dependencies

**2 December 2026 applicability.** The local development decision below remains historical evidence. D-19 now fixes the mobile stack and simultaneous release; the subsequent owner clarification assigns mobile calculations to the ASTRO server. Mobile release packaging and native build evidence remain open.

30 November 2026 · Adopted for Batch A local development · §3.3, M31

Run PostgreSQL 16 and Redis 7 with Docker Compose. Bind ports to loopback, use service health checks and keep PostgreSQL data in a named volume. An ignored .env supplies local configuration. Major-version image tags permit patch updates; exact image digests can be selected when CI is established.

This keeps local setup independent of cloud hosting, D-15 residency and ephemeris procurement. Native applications and production deployment remain later decisions.

The cross-platform setup entry point uses the Node standard library, already required by the planned Next.js client. It performs exclusive first-use creation of .env and delegates validation to Compose.

For the S0-03 development backend, use a digest-pinned CPython 3.12/uv image and uv.lock for runtime and test dependencies. Pydantic Settings reads the environment. Each readiness request opens short-lived asyncpg and redis.asyncio connections in parallel and closes them after use. This keeps health probes independent of future application pools and removes startup dependency ordering. The development API binds to loopback on the host and runs as a non-root container user.
