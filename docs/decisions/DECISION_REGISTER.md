# Decision register

30 November 2026. Plan §4 governs the decision, accountable role and milestone. Named assignees and calendar deadlines await owner confirmation. [Source](../project/Devotional_Companion_App_Final_Project_Plan.md)

## Resolved defaults pending applicable sign-off

| ID | Subject | Default | Rationale or confirmation |
|---|---|---|---|
| D-01 | Ayanamsha | Lahiri (Chitrapaksha); others selectable in settings | Most common in Indian practice. Tradition advisor confirms. |
| D-03 | Outer planets | Hidden by default; optional advanced view labelled "Modern outer planets (Western astronomy, not used in Vedic calculations)" | Keeps expected information without implying Vedic meaning. |
| D-04 | Combustion orbs | Moon 12, Mars 17, Mercury 14 (12 retrograde), Jupiter 11, Venus 10 (8 retrograde), Saturn 15 degrees; table versioned | Commonly used values; texts differ. |
| D-06 | Unknown birth time | Day-range method (M02 BR-02.1) | Avoids inventing a Nakshatra. |
| D-07 | Dasha display | Show start and end dates. Year length: calendar-year arithmetic (adding whole calendar years), which reproduces TC-DASHA-01. Other conventions are config variants. | The sample's nine end dates all fall on 20 May across 104 calendar years. |
| D-10 | Panchang calculation system | Drik (Thirukanitha), one convention, one region at launch | Computable from the ephemeris. Vakya needs its own tables. Shown on screen. |
| D-19 | Platform | Web/PWA first | See 3.3. |
| D-21 | Dasha wording | As in 1.5 | Protects R3. |

## Open decisions and closed D-08

| ID | Decision and recorded proposal | Owner | Due by |
|---|---|---|---|
| D-02 | Node type, mean or true. Test both against TC-REF-01 in Sprint 0; default mean node if inconclusive. | Tradition advisor | M03 build |
| D-05 | House system. Proposed: whole-sign for the Rasi chart, Sripati/Bhava Chalit as an optional view. | Tradition advisor | Phase 2 (M07) |
| D-08 | Closed: TC-DASHA-01 discrepancy resolved (see D.2). | None | None |
| D-09 | Tamil transliteration convention | Language reviewers | M12 build |
| D-11 | Payment gateway | Product and finance | Phase 1C |
| D-12 | Plans, prices, free tier | Product and business | Phase 1C |
| D-13 | Grace period and refund policy | Business and legal | Phase 1C; account-deletion grace (7 days proposed) before 1A |
| D-14 | Minimum age. Default: under 18 only with verifiable parental consent. | Legal | M01 build |
| D-15 | Data residency | Legal and engineering | Infra setup |
| D-16 | Restricted (initiation-only) content policy | Tradition advisor | M09 publish |
| D-17 | Parihara scope | Tradition advisor and product | Phase 2 |
| D-18 | Support impersonation policy | Security | M23 build |
| D-20 | Offline reading policy | Product and rights | Phase 2 |
| D-22 | Sunrise standard (upper limb or disc centre, refraction) | Tradition advisor | M18 build |

Ephemeris licensing is OPEN. Engineering and the project owner must document an approved provider route and validation evidence before production use. Initial Dasha balance rounding requires separate evidence from D-07 whole-year stepping.

The master prompt revises the sprint task IDs. Provider contract work belongs to S0-06 and reference evidence to S0-07. Decision owners and deadlines continue to follow plan §4.

1 December review: no new provider, node type or calendar approximation was approved. S0-07 Increment 2 depends on private TC-REF-01 source evidence. S0-12 depends on the advisor, content lead, owner and applicable counsel sign-offs. Keep the original Section 4 due phases for later decisions. The handling of a missing leap-day anniversary and initial fractional balance conversion await confirmed conventions.
