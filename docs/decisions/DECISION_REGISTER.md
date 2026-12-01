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

## S0-12 Increment 1 · Ephemeris licensing options · 1 December 2026

Decision OPEN. The working assumption is a proprietary, browser-accessed ASTRO service with calculations performed on its server. The owner still needs to confirm the licensee, client ownership, distribution and any business API customers. Under v1.2, Appendix L accepts a signed Swiss Professional licence or a JPL-based alternative that passes the reference tests. An AGPL product model would require an explicit owner decision to revise that baseline. [Project Plan v1.2, M03 and Appendix L](../project/Devotional_Companion_App_Final_Project_Plan.md)

### Published terms and components

Primary sources below were reviewed on 1 December 2026. Each route includes numerical data as well as executable software.

| Route | Software and data | Published terms relevant to hosting |
|---|---|---|
| Swiss AGPL | Swiss Ephemeris C library and Astrodienst compressed ephemeris files. Any language binding adds a component to review. | Astrodienst requires the licence choice before distribution or public service activation and describes the AGPL route as requiring a compatible licence for the project. AGPLv3 §13 requires a modified version to prominently offer corresponding source at no charge to remote users who interact with it. Counsel must assess the covered work and any distribution obligations for ASTRO's actual integration. [Astrodienst licensing](https://www.astro.com/swisseph/swephinfo_e.htm) · [GNU AGPLv3, 19 November 2007](https://www.gnu.org/licenses/agpl-3.0.html) |
| Swiss Professional | Same C engine and compressed files under contract. Check the actual binding's terms separately under §13. | The published form covers licensee-owned browser services and distributed apps, including clients that call the server. CHF 700 covers unlimited licensee projects for six years. Continued service requires renewal. Each outside business using the API needs its own licence, the API documentation must disclose this, and the licensee must report customer contact details. Effectiveness requires full payment and both signatures. [Astrodienst contract §§1–4, 13–14, updated 30 November 2026](https://www.astro.com/swisseph/secont_e_2609.pdf) |
| Local JPL data via Skyfield | Candidate Python library Skyfield and its dependencies, with an official DE440s SPK kernel and versioned time data. DE440s spans 1849–2150. | Skyfield's MIT terms permit commercial use and require retaining the copyright and permission notice in copies or substantial portions. Data rights are separate. NAIF permits redistribution of unmodified NAIF kernels and directs users to the originating organisation for third-party kernels. Confirm the provenance and accompanying terms of each chosen file, including time tables, before bundling it. [Skyfield licence](https://github.com/skyfielders/python-skyfield/blob/master/LICENSE) · [Skyfield kernel guide](https://rhodesmill.org/skyfield/planets.html) · [JPL data description, 21 December 2020](https://ssd.jpl.nasa.gov/planets/eph_export.html) · [NAIF usage rules](https://naif.jpl.nasa.gov/naif/rules.html) |

### Engineering assessment under M03

- **Both Swiss routes.** The calculation path and validation effort are shared. Pin the engine, binding and data hashes. Configure sidereal mode, coordinate flags and node choice explicitly. Check the returned ephemeris flags and test missing files so a fallback engine cannot silently supply reference results. Verify longitude, speed, retrograde and Ascendant against matched references. [Swiss Ephemeris programming interface](https://www.astro.com/swisseph/swephprg.htm)
- **JPL route.** Budget for an ASTRO adapter and convention implementation. Convert historical civil time to UTC and ephemeris time, select bodies and observing centre, and transform the resulting vectors to the required apparent ecliptic coordinates of date. Implement and test Lahiri conversion, node definitions, Ascendant and combustion. Verify body-centre versus barycentre choices, wraparound and retrograde near stations. Pin kernel, time tables and dependencies for reproducible offline runs.
- **Common acceptance.** M03 requires internal precision of 0.0001° or better, convention version and calculation timestamp, plus tests for all nine Grahas, ayanamsha switching and time zones. Measure circular longitude differences against the underlying ephemeris within 0.001°. Compare matched configurations with JPL Horizons after ayanamsha conversion and at least two independent Kundli programs, documenting each tolerance (initial target 0.01°) and discrepancy. Record shared JPL data provenance when interpreting independence. Appendix D.5/D.6 reference evidence and the 20-profile requirement remain outstanding. TC-REF-01 lacks its original configuration record. This brief supplies no astronomical validation.

### Questions awaiting decisions

| Accountable role | Question | Evidence needed |
|---|---|---|
| Project owner | Will ASTRO stay proprietary? Who owns the service and clients, and will third-party businesses consume the API or receive images containing the engine or data? | Dated deployment and distribution scope. Explicit plan change if pursuing AGPL. |
| Legal counsel | For AGPL, which server, binding and client components are covered, and how would users receive corresponding source? | Written scope and obligations against the owner-confirmed architecture. |
| Legal counsel | For Professional, do the entity, hosting arrangements, binding, API disclosure and customer reporting satisfy the contract and privacy obligations? | Reviewed contract edition and any necessary written provider clarification. |
| Project owner | Can the project fund the Professional term and assign renewal responsibility, or fund implementation and validation of the JPL route? | Budget and named accountable role before commitment. |
| Legal counsel | Which notices and redistribution or export conditions apply to the exact Skyfield dependency set, kernel and time files in hosted or distributed images? | Component inventory from engineering and a per-artifact rights review. |
| Engineering lead | Which pinned artifacts, coverage dates, conventions and comparison cases can reproduce M03 results? What effort does each path require? | Candidate bill of materials, effort estimate and reproducible validation design. |
| Tradition advisor | Which node convention and comparison settings should govern golden cases? | D-02 decision and independently documented settings for each reference. |

Provider selection, procurement and TC-REF-01 validation remain open. Phase 1A requires separate owner approval.
