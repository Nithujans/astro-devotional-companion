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

## S0-12 Increment 2 deployment rights assessment

**1 December 2026 · Assessment complete. Provider selection, procurement and independent astronomical verification OPEN.** This extends the Increment 1 licensing brief above. Its proprietary, owner-operated service is a planning assumption. D-19 establishes the first client platform only.

### What the repository establishes

| Status | Finding and evidence |
|---|---|
| CONFIRMED | Web/PWA first is the planned product. Native is a later Phase 2 decision. Project Plan v1.2 §§3–4, D-19 and M03 describe the client, server and calculation responsibilities. [Canonical plan](../project/Devotional_Companion_App_Final_Project_Plan.md) |
| CONFIRMED | Local development runs web, backend, PostgreSQL and Redis with loopback host bindings. Production hosting and residency are separate decisions. [Compose](../../docker-compose.yml) · [ADR-0001](ADR-0001-foundation.md) |
| CONFIRMED | S0-06 provides a Python protocol with provider version, UTC instant, body, ayanamsha and mean/true node parameters. The backend lock has no Swiss Ephemeris, Skyfield or jplephem entry. [Provider boundary](../../apps/backend/app/integrations/ephemeris.py) · [Backend lock](../../apps/backend/uv.lock) |
| UNDECIDED | The reviewed plan, ADRs and register identify project roles but supply no verified legal entity, signing authority, copyright assignment, or ownership record for backend, PWA or future native clients. Repository access and authorship are insufficient evidence of title. |
| UNDECIDED | Production operator, client distribution, customer hosting, commercial tenants, third-party business API access and transfer of binaries or data need owner confirmation. Local API endpoints establish no customer entitlement. |

### Deployment scenarios for counsel

Each row is a hypothetical commercial arrangement, including the ownership assumption in the first row. The column entries identify what counsel should assess for that scenario.

| Scenario | Swiss AGPL | Swiss Professional | JPL data via Skyfield |
|---|---|---|---|
| Owner-operated web/PWA | Identify covered server changes, remote source offer and code delivered to browsers. | Verify licensee owns server software and client, and browser access fits §2. | Inventory server kernel and time tables; inspect assets actually sent to or cached by browsers. |
| Native applications | Determine whether the engine or covered client code ships; review corresponding source and store terms. | §2 includes a distributed app calling the calculation server. Establish publisher and copyright holder for each app. | Distinguish a thin client from on-device calculations. Inventory notices and rights in any packaged library or offline kernel. |
| Client-owned deployment | Delivery of source, binaries or container images triggers a conveyance review; assess customer modifications and hosting separately. | Identify the customer's licence or documented transfer. Under §15 a transfer ends the original holder's licence and requires notice. | Identify what crosses into the customer's environment, including layers and kernels. Obtain terms for each redistributed artifact. |
| Hosted multi-tenant service | Map the covered program and remote users across tenant boundaries. | Distinguish browser users from independent businesses consuming an API. Seek written clarification for reseller or white-label access under §§2–3. | Document who operates the service and whether tenants can retrieve raw data or images alongside calculated outputs. |
| Third-party business API | Assess network interaction and source access for the covered version. Document any SDK distributed separately. | §3 requires outside business API users to obtain their own licences before use, API documentation to disclose this and the operator to report customer details. Counsel reviews privacy and contracting. | Distinguish calculated responses, bulk kernel delivery and client SDKs. Confirm rights for each offered product. |

### Authoritative evidence for commercial review

- **Swiss AGPL.** Retain the upstream notice for each proposed C library, binding and compressed data release. Map the covered work, modifications, remote source offer under §13 and conveyed copies under §§4–6. Commercial charging alone does not resolve source obligations. Counsel reviews compatibility and the owner decides whether to propose a change to Appendix L. [Provider licensing notice](https://raw.githubusercontent.com/aloistr/swisseph/master/LICENSE) · [GNU AGPLv3](https://www.gnu.org/licenses/agpl-3.0.html)
- **Swiss Professional.** Review the September 2026 form updated 30 November, including §§2–4, 10, 13–16. Obtain evidence of copyright ownership, binding terms, contract signatures, payment and renewal responsibility before treating coverage as effective. The published CHF 700 six-year offer is a budget input. Procurement authority and any customer reporting process remain open. [Astrodienst contract](https://www.astro.com/swisseph/secont_e_2609.pdf)
- **JPL alternative.** Candidate inventory includes Skyfield (MIT, retain notices), its SPK reader and numerical dependencies, a DE440s kernel, leap-second and Earth-rotation/time data. Engineering must identify exact releases, distributors and hashes. Counsel reviews per-release licences, notices, commercial hosting and redistribution for each delivered component. JPL describes the numerical data; NAIF distinguishes its own kernels from third-party files. Require the actual kernel origin and terms before relying on redistribution permission. [Skyfield licence](https://raw.githubusercontent.com/skyfielders/python-skyfield/master/LICENSE) · [Skyfield installation](https://rhodesmill.org/skyfield/installation.html) · [JPL export description](https://ssd.jpl.nasa.gov/planets/eph_export.html) · [NAIF rules](https://naif.jpl.nasa.gov/naif/rules.html)

### Technical validation evidence required

Engineering lead owns AC-03.1–3. After route approval, exercise the existing provider boundary and identify any additional operations required for speed, retrograde and Ascendant. Pin software, kernel hashes, time tables, historical zone data, coordinate frame and calculation flags. Record D-01 Lahiri variant, D-02 node mode, convention version and calculation timestamp. Replay the same instant and configuration to verify reproducibility. On Swiss, detect a fallback engine; on JPL, verify time scales, body centres, frame conversion and derived Lahiri/node algorithms independently.

Astronomy lead owns the golden comparison report. Use exact integer boundary cases and all nine Grahas, including ayanamsha switching and time-zone conversion. For permitted reference profiles record inputs, source version, conventions and circular longitude residuals. Apply M03 internal precision of 0.0001° or better and Appendix D.5 limits of 0.001° versus the underlying ephemeris and initially 0.01° versus independent programs. Compare matched Horizons output after ayanamsha conversion and at least two independent Kundli programs; document per-program tolerances and discrepancies. Identify shared JPL data lineage. The tradition advisor owns D-02. The golden harness exercises known mathematics; B02 still lacks the original TC-REF-01 settings, permission and review evidence, and 19 further profiles are outstanding. [Golden manifest](../../data/golden-tests/manifest.json)

### Decision handoff

| Decision role | Open question | Evidence required to advance |
|---|---|---|
| Project owner | Which legal entity operates, signs and owns each server and client? Which deployment scenarios, tenants and API customers are intended? | Dated declaration by scenario and references to IP assignments, commissioning agreements or client contracts for counsel. |
| Legal counsel | Does the chain of title and each component's licence cover the proposed operator, distribution, remote access, commercial activity and disclosure obligations? | Written per-scenario finding tied to named artifacts and contract sections; provider clarification for ambiguity. |
| Project owner, accountable for procurement | Which option can be funded and who can sign, pay and renew? | Owner budget and authority decision after counsel and engineering review. Selection and procurement remain OPEN. |
| Engineering lead | Which artifacts ship, and what implementation effort and reproducibility evidence does each route require? | Versioned bill of materials by delivery target, effort estimate and M03 test design. |
| Tradition advisor | Which mean/true node convention applies under D-02? | Dated decision based on eligible comparison evidence. |
| Astronomy lead | Are the reference inputs, permissions, independent reviewers and comparison results sufficient for D.5/D.6? | Record B02 evidence and discrepancies per profile. Independent astronomical verification remains OPEN. |

## S0-12 Increment 3 owner declaration intake

**Intake reviewed 1 December 2026. BLOCKED on owner evidence (B03).** No dated declaration or non-sensitive agreement reference accompanied the request or was identified in the reviewed workspace records. The date above is the review date. [Increment 2 assessment](#s0-12-increment-2-deployment-rights-assessment)

| Missing declaration field | Evidence needed from the project owner |
|---|---|
| Declaration date and proposed legal operator | Dated statement identifying the entity or individual who would operate the service. |
| Signing authority | Signing role, scope of authority and a non-sensitive reference to its basis. |
| Server software ownership | Proposed rights holder and basis for rights in employee, contractor or externally supplied code, as applicable. |
| Client software ownership | Rights holder and basis for the PWA and each contemplated native or customer client. Identify who publishes each client. |

For agreements held outside Git, supply only an owner-approved record ID or short reference, date and custodian. No reference has been supplied. Counsel owns review of title and authority once the owner supplies the evidence.

| Scenario | Owner disposition | Specific missing answer |
|---|---|---|
| Owner-operated web/PWA | UNDECLARED | D-19 confirms web/PWA first. Will the proposed operator own and run it? |
| Native applications | UNDECLARED | Phase 2 is a planning horizon. Does the owner intend to publish a native client or bundle calculations? |
| Client-owned deployments | UNDECLARED | Will customers own clients or receive server images, code or data? |
| Hosted multi-tenant services | UNDECLARED | Will distinct businesses access a hosted tenant or resell access? |
| Third-party business API access | UNDECLARED | Will outside businesses call the calculation API for their own products? |

The project owner supplies INTEND, EXCLUDE or UNDECIDED for each row. UNDECLARED records missing testimony and implies none of those choices.

| Route | Question ready for counsel to frame against the Increment 2 sources | Evidence still needed for an ASTRO-specific answer |
|---|---|---|
| Swiss AGPL | Which components could fall within source obligations on remote interaction or distribution, and could ASTRO satisfy them under its intended product model? | Engineering lead supplies component versions, changes, linking and delivery boundaries. Owner supplies deployment intent and willingness to publish covered source or seek a plan change. |
| Swiss Professional | Which entity must hold and sign the licence? Do app ownership, business API use or a client transfer trigger contract §§2–3 or §15? | Owner supplies title and authority references, customers and delivery model. Engineering identifies binding and shipped artifacts. Counsel records coverage and any need for written provider clarification. |
| JPL data via Skyfield | Which notices and rights apply to commercial hosting, shipping code or images, and redistributing kernels or time tables? | Engineering lead supplies a versioned inventory, origin and terms by artifact. Owner identifies recipients and whether they receive calculated outputs or underlying files. Counsel records findings by artifact and delivery model. |

Project owner retains procurement responsibility. Provider selection and procurement remain OPEN. TC-REF-01 independent validation remains OPEN under B02. Phase 1A remains gated.
