# Database foundation

The only implemented database object is Alembic revision tracking. Revision 0001_baseline deliberately contains zero product tables. Run `docker compose exec backend alembic upgrade head` and inspect `alembic current`. Test downgrades only on disposable data. Schema updates are explicit developer operations, separate from API startup.

Appendix C of the [plan](../project/Devotional_Companion_App_Final_Project_Plan.md) describes proposed entities. Users own profiles and consent records. Calculation runs refer to a profile, versioned conventions and ephemeris version. Each approved prayer version references an edition, passage, rights decision, review and text hash. Translations and rules point to immutable versions. Calendar, commerce, reading history and support records belong to their planned phases. Approve retention, access boundaries and migrations before creating those tables.
