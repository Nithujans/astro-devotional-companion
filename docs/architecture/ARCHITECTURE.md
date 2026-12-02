# Foundation architecture

Plan §3.3 and D-19 place the Next.js PWA and React Native + Expo + TypeScript Android/iOS clients in front of a versioned FastAPI modular monolith. PostgreSQL owns durable records. Redis supplies transient state. S3-compatible storage is planned for controlled assets. Batch A configures local PostgreSQL and Redis.

Mobile clients request calculated results from the ASTRO backend. The ephemeris runtime and data remain on ASTRO infrastructure. Separate customers access the owner-operated service.

M03 obtains versioned positions through a provider adapter. M05 and M06 operate on explicit integer inputs independently of HTTP, storage and ephemeris selection. Birth Moon and daily Moon are separate inputs. FR-03.14 excludes coarse time-bin position caching.

M10 source provenance and M11 human review precede publication. Recommendation rules consume approved versions. See the [module map](DIRECTORY_STRUCTURE.md) for later module placement.

## System context (target)

```mermaid
flowchart LR
  Reader --> Web[Web/PWA client]
  Reader --> Mobile[Android and iOS]
  Mobile --> API
  Reviewer[Authorized content reviewer] --> Web
  Web --> API[ASTRO modular monolith]
  API --> Source[Private source storage]
  API --> Provider[Approved ephemeris provider]
```

## Backend components (target)

```mermaid
flowchart TD
  Routes[Versioned API] --> Services[Application services]
  Services --> Math[Pure calculation domain]
  Services --> Adapter[Ephemeris adapter contract]
  Services --> Review[Content and provenance workflow]
  Services --> DB[(PostgreSQL)]
  Review --> DB
  Services --> Cache[(Redis)]
```

The [directory blueprint](DIRECTORY_STRUCTURE.md) maps M01–M35, including cross-cutting modules. Create app, package, data and infrastructure directories as their first implementation lands. Only PostgreSQL and Redis are configured in this batch.
