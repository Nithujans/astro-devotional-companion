# Sprint 0 risks

| Risk | Owner role | Control and evidence needed |
|---|---|---|
| A reference fixture could give false confidence in astronomical accuracy. | Astronomy lead | Record inputs, conventions, independent provenance and tolerances per Appendix D. Keep incomplete cases blocked. |
| An incompatible provider licence could delay M03. | Engineering and project owner | Document permitted uses and provider validation before integration. |
| Unverified text or insufficient rights could reach publication. | Content lead | Record permission, independent verification, reviewer qualifications and immutable version per M09–M11. |
| Birth data could appear in tests or logs. | Security lead | Use synthetic fixtures, enforce log redaction and verify M25/M26 controls before user data enters the system. |
| Local startup may differ from CI. | Engineering | Lock application dependencies, exercise readiness and migration checks in CI. |

See the [decision register](DECISION_REGISTER.md) for milestones and [blockers](../sprints/sprint-00/BLOCKERS.md) for outstanding evidence.
