# Foundation architecture

Plan §3.3 and D-19 place the installable Next.js client in front of a versioned FastAPI modular monolith. PostgreSQL owns durable records. Redis supplies transient state. S3-compatible storage is planned for controlled assets. Batch A configures local PostgreSQL and Redis.

M03 obtains versioned positions through a provider adapter. M05 and M06 operate on explicit integer inputs independently of HTTP, storage and ephemeris selection. Birth Moon and daily Moon are separate inputs. FR-03.14 excludes coarse time-bin position caching.

M10 source provenance and M11 human review precede publication. Recommendation rules consume approved versions. See the [module map](DIRECTORY_STRUCTURE.md) for later module placement.
