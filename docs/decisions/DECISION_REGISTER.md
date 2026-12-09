# Decision register

**Current public-case checkpoint, 5 December 2026.** All four outstanding files were retrieved on 5 December 2026. NumPy 2.3.5 matches PyPI SHA-256. DE440s matches NAIF MD5; its SHA-256 is local. Both time-table SHA-256 values are local only. The Moon (301) and Earth (399) type-2 J2000 segments relative to barycentre 3 cover 2025-01-01. UT1 records for MJD 60676 and 60677 and the effective leap offset of 37 seconds cover the proposed instant. The inertial geocentric case uses no rotating surface observer. The existing proposal remains geometric Moon from Earth at 2025-01-01T00:00:00Z, fixed Horizons J2000 ecliptic, using TDB for the kernel. No Horizons request or numerical comparison ran. Engineering owns runtime compatibility; astronomy lead owns configuration acceptance. Counsel reviews the four hashed NumPy notices, bundled-library conditions, kernel/time-data and reference-output rights for hosted commercial use and image copying. Mobile receives results only. Owner retains provider selection and procurement. [Artifact evidence](ephemeris-candidates.json).

## S0-12 server-side ephemeris decision

**4 December 2026 · Project owner decision.** Exclude Swiss Ephemeris, its bindings, ports and numerical files from the product. Pursue Skyfield with JPL data on the ASTRO backend. Clients receive calculated results. Earlier licensing assessments below are historical. The implementation direction is decided; exact artifacts, permitted use and astronomical acceptance are still unverified.

| Evidence needed before a comparison | Accountable role |
|---|---|
| Record exact Python, Skyfield, jplephem, NumPy and resolved dependency versions; identify official release sources, distribution filenames and SHA-256 hashes. Verify compatibility and dependency licences for the pinned artifacts. | Engineering lead |
| Select the exact JPL SPK filename and release (DE440s is a candidate). Verify body and date coverage, originator, official download URL, retrieval date and SHA-256. Compare with a trusted upstream digest when available and record how provenance was established otherwise. Inventory leap-second and Earth-orientation/time inputs the same way. | Astronomy and engineering leads |
| Record dated terms and notices separately for each software distribution, kernel, auxiliary table and reference output. Confirm commercial hosted calculations, calculated-result delivery, internal storage and deployment-image copying. Record unresolved rights questions and reviewer disposition before use. | Counsel and project owner |

**Acceptance criteria for one public case.** After artifact and use review, predeclare one non-personal UTC instant and body (for example, the geocentric Moon). Save the reproducible Horizons query, response provenance, time scales, observer centre, apparent/geometric corrections, ecliptic frame and precision. Match these settings on both sides. For sidereal output, record the versioned Lahiri convention and apply the same conversion to the reference. An unmatched setting leaves the case blocked.

Record both longitudes before display rounding and their shortest circular angular difference. Apply the Appendix D.5 engine-to-underlying-ephemeris limit of 0.001° to a separately identified baseline; report the Horizons residual separately against the predeclared per-program tolerance (initial target 0.01°). Record actual values, pass/fail, discrepancies and a repeat run with identical inputs and hashes. Disclose shared JPL data lineage. One passing case supplies preliminary evidence only. M03 multi-program checks, the 20-profile requirement and independent TC-REF-01 validation remain open. [Project plan, M03 and Appendix D.5](../project/Devotional_Companion_App_Final_Project_Plan.md)


**Current delivery and rights, 2 December 2026.** One public launch covers M01–M35 and all specified capabilities on web/PWA, Android and iOS together. Internal milestones sequence implementation only. Web uses React/Next.js, mobile uses React Native + Expo + TypeScript, and the backend uses Python/FastAPI. The owner confirmed the complete public launch date of **14 January 2027** and requires completion beforehand. Mobile calls the ASTRO backend for results. The ephemeris library and data stay on ASTRO infrastructure. Separate customers receive user access only. Customer-operated deployments and transfers of backend images, source and ephemeris files are outside the clarified delivery model. Hosted multi-tenant service and third-party business API access remain excluded. This clarification supersedes the earlier customer-deployment interpretation in the [owner intake](#current-owner-response). The January date refers to launch. An executed ownership declaration date, title references and signing authority remain unverified. Counsel must assess the hosted service and distributed mobile client; provider approval and procurement remain open.

Current decisions reconciled 2 December 2026. Plan §4 governs the decision, accountable role and milestone. Named assignees and intermediate milestone dates await confirmation. [Source](../project/Devotional_Companion_App_Final_Project_Plan.md)

## Resolved defaults pending applicable sign-off

| ID | Subject | Default | Rationale or confirmation |
|---|---|---|---|
| D-01 | Ayanamsha | Lahiri (Chitrapaksha); others selectable in settings | Most common in Indian practice. Tradition advisor confirms. |
| D-03 | Outer planets | Hidden by default; optional advanced view labelled "Modern outer planets (Western astronomy, not used in Vedic calculations)" | Keeps expected information without implying Vedic meaning. |
| D-04 | Combustion orbs | Moon 12, Mars 17, Mercury 14 (12 retrograde), Jupiter 11, Venus 10 (8 retrograde), Saturn 15 degrees; table versioned | Commonly used values; texts differ. |
| D-06 | Unknown birth time | Day-range method (M02 BR-02.1) | Avoids inventing a Nakshatra. |
| D-07 | Dasha display | Show start and end dates. Year length: calendar-year arithmetic (adding whole calendar years), which reproduces TC-DASHA-01. Other conventions are config variants. | The sample's nine end dates all fall on 20 May across 104 calendar years. |
| D-10 | Panchang calculation system | Drik Tamil baseline plus specified regional conventions before launch | Computable from the ephemeris. Vakya needs its own tables. Shown on screen. |
| D-19 | Platform | Web/PWA, Android and iOS together | Owner-confirmed 2 December 2026, plan §3.3. React Native + Expo + TypeScript for mobile. |
| D-21 | Dasha wording | As in 1.5 | Protects R3. |

## Open decisions and closed D-08

| ID | Decision and recorded proposal | Owner | Due by |
|---|---|---|---|
| D-02 | Node type, mean or true. Test both against TC-REF-01 in Sprint 0; default mean node if inconclusive. | Tradition advisor | M03 build |
| D-05 | House system. Proposed: whole-sign for the Rasi chart, Sripati/Bhava Chalit as an optional view. | Tradition advisor | Complete launch (M07) |
| D-08 | Closed: TC-DASHA-01 discrepancy resolved (see D.2). | None | None |
| D-09 | Tamil transliteration convention | Language reviewers | M12 build |
| D-11 | Payment gateway | Product and finance | Complete launch |
| D-12 | Plans, prices, free tier | Product and business | Complete launch |
| D-13 | Grace period and refund policy | Business and legal | Complete launch; account-deletion grace (7 days proposed) before account implementation |
| D-14 | Minimum age. Default: under 18 only with verifiable parental consent. | Legal | M01 build |
| D-15 | Data residency | Legal and engineering | Infra setup |
| D-16 | Restricted (initiation-only) content policy | Tradition advisor | M09 publish |
| D-17 | Parihara scope | Tradition advisor and product | Complete launch |
| D-18 | Support impersonation policy | Security | M23 build |
| D-20 | Offline reading policy | Product and rights | Complete launch |
| D-22 | Sunrise standard (upper limb or disc centre, refraction) | Tradition advisor | M18 build |

Ephemeris licensing is OPEN. Engineering and the project owner must document an approved provider route and validation evidence before production use. Initial Dasha balance rounding requires separate evidence from D-07 whole-year stepping.

The master prompt revises the sprint task IDs. Provider contract work belongs to S0-06 and reference evidence to S0-07. Decision owners and deadlines continue to follow plan §4.

## Dated assessments through 1 December 2026

The following assessments preserve the v1.2 assumptions used at the time. Current platform and release decisions are above.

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

Follow-up intake, 1 December 2026. The owner returned the declaration template with all fields blank. Declaration date, operator, signing authority, server and client rights holders, and supporting references remain outstanding. All five deployment scenarios retain UNDECLARED status.

### Current owner response

Evidence is the project owner's follow-up message in the S0-12 Increment 3 intake, reviewed 1 December 2026. It supersedes the blank intake above. Owner-specified declaration date: **14 January 2027**, later than the intake review date. This records the date supplied; signature, execution and effective authority have no independent evidence.

The project owner proposes to operate ASTRO and sign in the owner role on the basis of their own decision. They describe themselves as the client and developer and claim the server, PWA and native client software rights personally. These are owner statements. No separate evidence reference for title or signing authority was supplied.

| Deployment scenario | Owner disposition | Scope |
|---|---|---|
| Owner-operated web/PWA | INTEND | Owner answered yes. |
| Native applications | INTEND | Owner answered yes. D-19 keeps implementation in a later phase. |
| Client-owned deployments | INTEND | The owner explicitly confirmed deployments owned or operated by a separate customer. |
| Hosted multi-tenant services | EXCLUDE | Owner answered no. |
| Third-party business API access | EXCLUDE | Owner answered no. |

The **project owner** supplies any available non-sensitive authority or ownership references. **Engineering** identifies which components and data would run on the server or ship with the intended PWA and native clients. **Counsel** reviews the owner's authority and title evidence, AGPL source obligations for those delivery paths, Professional coverage for owner-operated service and distributed clients, and per-artifact rights for the JPL route. For intended customer deployments, engineering identifies the delivered images, code and data. Counsel assesses AGPL conveyance, Professional customer licensing or transfer, and JPL artifact redistribution for those deliveries.

Provider selection and procurement remain OPEN. TC-REF-01 independent validation remains OPEN under B02. Phase 1A remains gated.

## S0-12 Increment 4 component and delivery inventory

**Reviewed 1 December 2026.** The [owner declaration](#current-owner-response) is the available non-sensitive reference for the proposed operator, signing role and claimed personal ownership of the backend, PWA and native clients. It carries the owner-specified date 14 January 2027, after this review. The intake establishes stated intent; independent evidence of title, signature and effective authority is outstanding. The owner intends three deployment scenarios and excludes hosted multi-tenant service and third-party business API access. [Increment 2 rights assessment](#s0-12-increment-2-deployment-rights-assessment)

**Repository evidence.** The [PWA manifest](../../apps/web/src/app/manifest.ts) declares standalone display and icons. The [web image](../../apps/web/Dockerfile) packages Next.js standalone output, static assets and public files. [Compose](../../docker-compose.yml) connects the web service to a separately built local backend. The [provider interface](../../apps/backend/app/integrations/ephemeris.py) declares a calculation contract. The [backend lock](../../apps/backend/uv.lock) and [web package manifest](../../apps/web/package.json) contain no Swiss Ephemeris, Skyfield or jplephem entry. These artifacts establish the foundation only. No release manifest specifying native or customer delivery was identified.

### Proposed contents by recipient

The two candidate calculation bundles are **Swiss** (ASTRO adapter, reviewed binding or direct C interface, Swiss library and compressed numerical files) and **JPL** (ASTRO conversion and convention code, Skyfield, jplephem SPK reader, NumPy and resolved dependencies, DE440s kernel and versioned leap-second/Earth-rotation tables). Both require release-specific time-zone data, convention configuration and notices. Swiss licensing changes rights for the same underlying artifacts. None of these bundles is approved or installed by this increment.

| Intended delivery | Where calculations could run | What the recipient would receive under that proposal | Evidence engineering needs |
|---|---|---|---|
| Owner-operated PWA | Owner backend holds one calculation bundle and its data. | Browser receives PWA assets and calculated responses. The proposed browser cache contains UI assets; offline ephemeris files are outside this proposal. | Browser build and cache inventory, backend image contents, actual data and response formats. |
| Native applications (later phase) | Thin client calls owner backend. An alternative offline build would run a supported port or binding and local data on-device. | Thin client delivers signed app, UI and networking code. Offline delivery would additionally ship a calculation runtime, files, notices and update mechanism. A mobile JPL port or embedded Python stack needs feasibility review. | Publisher, platform, selected delivery mode, app archive inventory and store conditions. |
| Separate-customer deployment | Customer operates the backend. Candidate delivery is a backend image with one bundle, web image and configuration; another option has the customer obtain data directly. | Customer receives image layers, software and notices. Embedded Swiss files or JPL/time files are transferred with the image. Direct acquisition would require documented upstream access and version checks. End users receive PWA assets and results. | Handoff agreement, operator and recipient, image bill of materials, source/binary scope, registry and data delivery method. |

### Published rights and questions for counsel

Primary sources reviewed **1 December 2026**. The questions below depend on actual packaging and contracts.

| Route | Published terms relevant to these deliveries | Question for counsel |
|---|---|---|
| Swiss AGPL | Astrodienst offers a dual licence and requires a choice before public service or distribution. AGPLv3 §13 addresses a modified program serving remote users. §§4–6 address conveying covered copies, including binaries and corresponding source. [Swiss licensing notice](https://raw.githubusercontent.com/aloistr/swisseph/master/LICENSE) · [GNU AGPLv3, 19 November 2007](https://www.gnu.org/licenses/agpl-3.0.en.html) | For the PWA and thin app, which server components are covered and how would remote users obtain source? For offline apps and customer images, what source, notices and installation information must accompany each build? Are store/customer terms compatible? Owner must address the Appendix L baseline before adopting this route. |
| Swiss Professional | The form covers licensee-owned browser services and distributed apps, including a client calling a server. It addresses outside businesses using an API (§3), notices (§10), binding terms (§13), payment/signature (§14) and transfer (§15). The published CHF 700 term lasts six years. [Astrodienst contract, updated 30 November 2026](https://www.astro.com/swisseph/secont_e_2609.pdf) | Does the proposed holder meet §2 for the owner server and native publisher? For a customer operating its own copy, which party must hold a licence and does a separate licence or transfer apply? Could any retained call to the owner's infrastructure bring §3 into scope despite the excluded business API model? Seek written clarification for the actual handoff. |
| JPL data via Skyfield | Skyfield and jplephem use MIT terms requiring notices with copies or substantial portions. NumPy has separate binary redistribution conditions. Confirm notices for the actual wheels and bundled libraries. [Skyfield licence](https://raw.githubusercontent.com/skyfielders/python-skyfield/master/LICENSE) · [jplephem licence](https://raw.githubusercontent.com/brandon-rhodes/python-jplephem/master/LICENSE.txt) · [NumPy licence](https://numpy.org/doc/stable/license.html) | For server-only use, which inputs and calculated outputs may be used commercially? For offline apps and customer images, which notices and conditions apply to each shipped library, kernel and time table? Does customer acquisition resolve any specific redistribution obligation? |

JPL documents the DE data product. NAIF distinguishes unmodified NAIF kernels from third-party files whose terms follow the originator. Document the distributor and accompanying terms for the exact DE440s and time files before treating them as redistributable. Skyfield's software licence alone supplies no data clearance. [JPL export information, 21 December 2020](https://ssd.jpl.nasa.gov/planets/eph_export.html) · [NAIF rules](https://naif.jpl.nasa.gov/naif/rules.html) · [Skyfield kernel guide](https://rhodesmill.org/skyfield/planets.html)

### Outstanding evidence and responsibility

- **Project owner:** Identify the contracting and publishing party, capacity to sign, third-party contributions and any assignments or commissioning agreements. Supply available non-sensitive record IDs, dates and custodians; the declaration is the only ownership reference supplied. Confirm the intended native mode and exact customer handoff. Procurement remains an owner decision.
- **Engineering lead:** Produce release-specific versions, hashes, dependency and data origins, notices and delivery manifests once packaging is specified. Inventory foundation image layers and client assets as well as the calculation bundle. Label unresolved versions explicitly.
- **Legal counsel:** Review title and authority against the references, assess each delivery under the candidate route, and record any provider clarification needed before use or purchase.
- **Astronomy lead and tradition advisor:** B02 reference evidence and D-02 convention review remain separate from rights review. [Plan M03 and Appendix L](../project/Devotional_Companion_App_Final_Project_Plan.md) govern validation and acceptance.

Provider selection, procurement and independent TC-REF-01 validation remain OPEN. Phase 1A remains gated.

## S0-12 Increment 5 hosted mobile delivery evidence

2 December 2026. The [recorded owner response](#current-owner-response) and the current delivery clarification at the top of this register establish owner intent. The owner claims personal ownership of the backend and clients and proposes signing in the owner role. The 14 January 2027 date is the launch target. Executed declaration date, chain of title and legal signing authority are **UNCONFIRMED**.

| Boundary | Repository evidence | UNCONFIRMED facts and evidence needed by counsel | Accountable role |
|---|---|---|---|
| Android/iOS distribution | D-19 specifies React Native, Expo and TypeScript. Mobile requests calculated results from the ASTRO server. The checkout has backend and web applications. No mobile release manifest, dependency lock or signed archive was identified. | Actual libraries, versions, transitive notices, embedded assets, local result storage, publisher and store distribution terms. Supply a release inventory and inspect the built archive for library/data exclusions. | Mobile engineering for artifacts; project owner for publisher |
| Owner backend | [Runtime manifest](../../apps/backend/pyproject.toml) lists FastAPI/Uvicorn, Pydantic Settings, SQLAlchemy/Alembic, asyncpg and Redis. The [lock](../../apps/backend/uv.lock) resolves the environment. The [image recipe](../../apps/backend/Dockerfile) builds the app and migrations. The [provider protocol](../../apps/backend/app/integrations/ephemeris.py) defines a boundary. The intended ephemeris runtime and numerical files stay on owner infrastructure. | Production image and exact ephemeris binding, dataset, release, hashes, rights and notices. Identify and review candidate artifacts before selection or use. | Backend engineering produces inventory; counsel assesses hosted-use rights |
| Web and customer access | The [web manifest](../../apps/web/package.json) declares Next.js, React and React DOM. The [web build](../../apps/web/Dockerfile) packages standalone output, static assets and public files. Separate customers receive user access only. | Actual released client/server bundles and distribution terms. No handoff of customer-operated images, source or ephemeris files is planned. | Web engineering and project owner |
| Legal and platform signing | Owner statement is the available non-sensitive ownership reference. Repository authorship and a platform build do not establish contractual authority. | Owner supplies non-sensitive references for title, contributions/assignments where applicable, signing capacity, store account holder and authorized release role. Release engineering supplies archive/build provenance and signing attestation references only. | Owner and release engineering supply evidence; counsel reviews authority |

Counsel should assess Swiss AGPL network/source and delivered-client obligations, Swiss Professional coverage for an owner-hosted service and server-backed distributed app, and JPL/Skyfield component, kernel and time-data rights for server use. The earlier customer-image analysis is historical. Provider selection, licence approval and procurement remain OPEN; the gate on dependent feature work (historically Phase 1A) remains in force.

Owner follow-up, 2 December 2026. The owner does not yet know the answers to the outstanding evidence questions. Supporting ownership records, publisher details and signing authority remain UNCONFIRMED. Revisit when evidence becomes available. Engineering owns the mobile build inventory.

## Candidate provenance checkpoint

4 December 2026. [Machine-readable artifact manifest](ephemeris-candidates.json). Exact candidate pins target the backend's CPython 3.12 on Debian Bookworm Linux x86-64. PyPI Requires-Python, Requires-Dist and wheel tags supply packaging evidence. Skyfield 1.53 declares certifi, jplephem, NumPy and sgp4 even for a planetary-only application; jplephem requires NumPy. tzdata is a separate candidate for Python zoneinfo. Only certifi 2026.11.20 appears in the current backend lock. There is no local backend venv and the Docker daemon was unavailable. Installed backend versions and import/runtime compatibility are UNCONFIRMED.

**Integrity.** Filename, source URL, publisher index digest and calculated digest have separate fields. Skyfield and SGP4 wheel bytes matched PyPI's SHA-256 and sizes. PyPI metadata is an external comparison with the downloaded bytes; no signing identity or independently verified release attestation was established. Inner data hashes were calculated from the checked Skyfield wheel. For jplephem, NumPy, certifi and tzdata complete byte verification remains outstanding. Obtain each exact filename from its versioned PyPI release, compare byte count and SHA-256, inspect METADATA and bundled licence files, then verify the complete resolver graph against the existing backend lock on the deployment architecture. These pins are a research snapshot. Review newer versions and advisories before adoption.

**Kernel and time coverage.** DE440s covers roughly 1849–2150. Confirm the requested body's centre, segment bounds, frame and time scale from the actual SPK before use. The NAIF directory publishes MD5, a useful secondary corruption check. Local kernel SHA-256 and independent publisher SHA-256 are unverified. Pin a specific release and hash, retain the old version, and rebaseline comparisons on change. [NAIF checksum list](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/aa_checksums.txt) · [Skyfield kernel guide](https://rhodesmill.org/skyfield/planets.html)

Skyfield's bundled iers.npz has 19,416 daily TT samples from JD 2441684.5005113888 to 2461099.500800741 (January 1973 through February 2026). Leap transitions in that table span July 1972 to January 2017. The last transition date does not establish freshness. Historical delta-T models and measured EOP have different validity; mark extrapolation explicitly. For a modern UTC/UT1 case, choose either a demonstrably current bundled table or an immutable reviewed IERS snapshot. For polar motion, document whether the chosen observable needs it and whether it was applied. The geocentric case can use an explicit UTC instant; civil birth inputs require separate historical zone and ambiguity handling. tzdata 2025.2 is an inspectable candidate; verify its IANA release, selected zones, historical transitions and newer corrections before use. Historical civil-time reliability is jurisdiction-specific, particularly before 1970. Pin data and never silently refresh during a comparison. [Skyfield time documentation](https://rhodesmill.org/skyfield/time.html) · [IANA release policy and data](https://www.iana.org/time-zones)

**Rights review.** The Skyfield, jplephem and sgp4 release metadata identify MIT terms. Retain applicable notices for copied software. NumPy's upstream BSD terms include binary notice conditions; inventory bundled libraries separately. certifi declares MPL-2.0 and tzdata declares Apache-2.0 for the package; bundled CA and timezone data require separate provenance review. IANA designates its database public domain except where otherwise stated. NAIF permits commercial SPICE use and redistribution of unmodified NAIF kernels subject to its published rules; third-party files require originator review. Counsel must confirm the exact DE440s file, auxiliary time tables, bundled archive contents and rights to commercial hosted results. The current mobile design delivers a client and calculated values. Shipping a kernel or runtime to a phone or customer, or offering a third-party business API, would change the rights review. No API permission, asset redistribution clearance or procurement approval is recorded. [NumPy licence](https://numpy.org/doc/stable/license.html) · [IANA terms](https://data.iana.org/time-zones/tzdb/LICENSE) · [NAIF rules](https://naif.jpl.nasa.gov/naif/rules.html)

**Gate before the public case.** Engineering verifies missing artifact bytes, provenance, platform compatibility and pinned time-data coverage. Counsel documents hosted-use and reference-output rights. The owner records route approval. Astronomy lead predeclares body, UTC epoch, observing centre, corrections, frame, Horizons query, convention and tolerances under the [existing D.5 criteria](#s0-12-server-side-ephemeris-decision). The public case, provider selection/approval, procurement, TC-REF-01 and dependent Phase 1A work remain gated.

## Unresolved artifact retry · 5 December 2026

The [candidate manifest](ephemeris-candidates.json) records exact bytes, hashes, archive notice paths and retrieval status. Five of six wheels now match their separately published PyPI index SHA-256 values. The new matches are jplephem 2.23 (MIT notice), certifi 2026.11.20 (Mozilla Public License) and tzdata 2025.2 (Apache notices). The archive-member hashes are local evidence only. Preserve MIT copyright and permission notices on distribution; counsel must review MPL-covered files and trust-store notices, Apache notices and underlying timezone data separately. NumPy's BSD terms require preserving notices for binary redistribution; the pinned wheel and its bundled native-library notices remain UNCONFIRMED. [NumPy terms](https://numpy.org/doc/2.3/license.html) · [certifi release](https://pypi.org/project/certifi/2026.11.20/) · [tzdata terms](https://raw.githubusercontent.com/python/tzdata/master/LICENSE)

NAIF publishes DE440s coverage from 1849-12-26 through 2150-01-22 and MD5 3917ee56769db332790c751e2168843d. No verified local SPK or independent SHA-256 is available here. The live leap-second document cites Bulletin 72 and expiry 28 June 2027; viewing its text does not establish byte identity. The exact public UTC epoch and body/centre configuration are unspecified. Engineering must capture the missing bytes and verify target segments, UT1 measured/predicted flags and leap validity at the astronomy lead's chosen epoch. Counsel must review hosted outputs, deployment copies and originator terms for kernel and time files. NAIF permits commercial use under published conditions and distinguishes NAIF kernels from third-party material. The owner's provider decision awaits that evidence. [NAIF segment summary](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/aa_summaries.txt) · [NAIF usage rules](https://naif.jpl.nasa.gov/naif/rules.html) · [IERS leap table](https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat)

## Public epoch proposal and targeted retry · 5 December 2026

### Public observation proposal

Proposed UTC epoch **2025-01-01T00:00:00Z**, target **Moon centre (NAIF 301)**, observing centre **Earth geocentre (NAIF 399, Horizons 500@399)**. This non-personal case was selected by engineering for astronomy-lead review. Proposed observable is geometric tropical longitude in the fixed J2000 ecliptic from the same-epoch Moon-minus-Earth vector. Match the Horizons IAU76/80 fixed obliquity of 84381.448 arcseconds on both sides. The proposal uses geometric positions with surface-site, light-time, stellar-aberration and refraction corrections excluded. UTC-to-TAI/TT/TDB handling and the exact unsubmitted Horizons request remain for review. The manifest lists proposed query fields and separate 0.001° underlying-ephemeris and 0.01° initial Horizons tolerances. Astronomy calculations and reference queries remain unexecuted. [Horizons definitions](https://ssd.jpl.nasa.gov/horizons/manual.html)

### Artifact integrity check

Retried only the pinned NumPy 2.3.5 wheel, DE440s, finals2000A.all and Leap_Second.dat, plus their publisher metadata, over official HTTPS. Curl returned exit 28 for all four artifacts; a second Node fetch transport returned ENOTFOUND for each host. Complete artifact bytes were unavailable. The [manifest](ephemeris-candidates.json) preserves the earlier retry record and adds these results. Existing verified wheel records were preserved.

PyPI still publishes SHA-256 0d8163f43acde9a73c2a33605353a4f1bc4798745a8b1d73183b28e5b435ae28 for the pinned CPython 3.12 Linux x86-64 NumPy wheel. PyPI displays publishing provenance; its attestation was not independently verified. NAIF still lists DE440s MD5 3917ee56769db332790c751e2168843d. Download-to-publisher digest comparisons remain BLOCKED. Publisher SHA-256 for the kernel and checksums for the two time files were not established from the consulted sources. [NumPy release](https://pypi.org/project/numpy/2.3.5/) · [NAIF checksums](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/aa_checksums.txt)

### Target-segment coverage check

NAIF's DE440s summary includes Moon 301 relative to Earth-Moon barycentre 3 and Earth 399 relative to 3, both within ET 1849-12-26T00:00:00 through 2150-01-22T00:00:00. Those published intervals contain the proposed epoch. The common-centre pair supports the proposed relative-vector path. Actual SPK segment bounds, frame, type and byte identity remain UNCONFIRMED until the kernel is retrieved and its metadata inspected. [Publisher summary](https://naif.jpl.nasa.gov/pub/naif/generic_kernels/spk/planets/aa_summaries.txt)

### Time-data validity check

The publisher's finals2000A.all text contains 2025-01-01, MJD 60676.00, and the following day. At the epoch, Bulletin A polar-motion and UT1 flags are I, with UT1-UTC 0.0462673 seconds. Bulletin B UT1-UTC is 0.0463221 seconds. The I flag identifies IERS values; P would identify prediction. A future comparison must explicitly select a consistent series and record interpolation. The proposed inertial geocentric observable has no rotating surface site requiring polar motion. [EOP data](https://maia.usno.navy.mil/ser7/finals2000A.all) · [Publisher format](https://maia.usno.navy.mil/ser7/readme.finals2000A)

The viewed leap table cites Bulletin 72 (July 2026), expires 28 June 2027, and supplies TAI-UTC 37 seconds from 1 January 2017, covering the proposed epoch. These observations establish publisher-text applicability. Complete pinned local snapshots and their SHA-256 values remain unavailable. [IERS leap table](https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat)

### Counsel review and owner approval routing

| Accountable role | Requested disposition | Status |
|---|---|---|
| Engineering lead | Retrieve the four exact artifacts, compare available publisher digests, inspect NumPy archive notices and local SPK metadata, and validate the Linux dependency graph when installation is authorised. | BLOCKED on artifact retrieval; runtime compatibility untested |
| Astronomy lead | Accept or revise epoch, target, centre, frame, corrections, exact Horizons request, time-series choice and conversion method before execution. | PROPOSED; awaiting review |
| Legal counsel | Review the exact NumPy wheel and bundled native-library notices, DE440s originator/NAIF terms, IERS/USNO table terms, hosted commercial calculations and delivery of calculated results, internal storage and deployment-image copies. Confirm reference-output reuse and required notices. | PENDING; exact wheel notices unavailable |
| Project owner | Record dated artifact-specific Skyfield/JPL route approval after engineering and counsel dispositions, including any conditions, permitted delivery and procurement authority. | PENDING; server-side direction recorded 4 December |

NumPy's published BSD terms impose notice conditions for binary redistribution. NAIF permits commercial SPICE use and redistribution of unmodified kernels distributed by NAIF, subject to its published rules; counsel must assess applicability to the actual file and proposed delivery. The IERS/USNO files' specific rights and reference-output reuse remain questions for counsel. This record assigns review responsibility without recording a legal conclusion or stakeholder approval. [NumPy terms](https://numpy.org/doc/2.3/license.html) · [NAIF rules](https://naif.jpl.nasa.gov/naif/rules.html) · [JPL ephemeris description](https://ssd.jpl.nasa.gov/planets/eph_export.html)

S0-12 remains PARTIAL and B03 OPEN. Dependencies were left uninstalled, calculations unrun and changes uncommitted. The next S0-12 provenance follow-up resumes the four artifact checks when official HTTPS retrieval works, then obtains astronomy, counsel and owner dispositions before any authorised public comparison.

5 December 2026: owner requested that independent engineering proceed while licensing review is deferred. Prepared and structurally checked an unsubmitted single-epoch Horizons vector request against the manifest. Public comparison, release rights and production approval remain pending. [Horizons API parameters](https://ssd-api.jpl.nasa.gov/doc/horizons.html).

5 December 2026, S0-12 provenance recheck. Fresh official downloads reproduced all four pinned byte counts and local SHA-256 values. NumPy matched the recorded PyPI SHA-256 and DE440s matched the recorded NAIF MD5. Publisher checksums for the time tables remain unconfirmed. The kernel segments and both time tables cover the proposed epoch. B03 remains OPEN for runtime compatibility, astronomy review, counsel disposition and dated owner route approval. [Verification](../sprints/sprint-00/TEST_RESULTS.md#s0-12-four-artifact-provenance-recheck).

### S0-12 public case configuration review

5 December 2026. Engineering reviewed the proposed single-epoch comparison against M03 AC-03.1, Appendix D.5 and the [candidate manifest](ephemeris-candidates.json). Astronomy-lead sign-off is pending.

| Setting | Engineering finding | Evidence required before accepting a result |
|---|---|---|
| Epoch and time scale | Agrees. The calendar TLIST selects 2025-01-01 at midnight. TIME_TYPE=UT requests UT input and output, interpreted as UTC at this modern epoch. DE440s uses TDB internally. | Lead to approve the versioned UTC to TAI to TT to TDB implementation. Record the returned epoch and time-scale label and reject a missing or conflicting label. |
| Target and centre | Agrees. COMMAND=301 and CENTER=500@399 specify the Moon from Earth's centre. Local type-2 segments 301/3 and 399/3 cover the epoch in frame 1. Subtract Earth from Moon at the same instant. | Record both body IDs and the ephemeris solution identifiers from the eventual response. The remote solution version remains unknown. |
| Frame and rotation | Agrees. ICRF with ECLIPTIC requests the fixed J2000 ecliptic. On the local equatorial vector use x'=x and y'=cos(epsilon)y+sin(epsilon)z with epsilon=84381.448 arcseconds; derive longitude with atan2(y',x'). Horizons already returns ecliptic components. | Lead to confirm axis sign, fixed epoch and use of unrounded components. Check the returned plane before computing a residual. |
| Corrections | Agrees. VECTORS with VEC_CORR=NONE requests geometric components in KM-S. Geocentric inertial geometry requires no surface location, refraction or polar-motion adjustment. | Require geometric output and matching units in the eventual response. |
| Tolerance and claim | Appendix D.5 sets 0.001 degrees against the underlying ephemeris and initially 0.01 degrees per independent program. The draft proposes the latter for a Horizons tropical diagnostic. Use the absolute shortest angular difference and inclusive thresholds. | Lead to confirm the diagnostic limit and how differing DE solutions will be documented. Full AC-03.1 also requires the ayanamsha conversion and at least two independent Kundli programs. One tropical case cannot close that requirement. |

Sources reviewed 5 December 2026. [JPL Horizons API parameter definitions](https://ssd-api.jpl.nasa.gov/doc/horizons.html) and [JPL Horizons manual, reference frames and time scales](https://ssd.jpl.nasa.gov/horizons/manual.html). The request remains unsubmitted. Runtime compatibility, licensing and owner route approval remain open.

### S0-12 astronomy lead disposition intake

5 December 2026 is the intake check date. No attributable, dated astronomy-lead review was supplied or found in the available project records. The [engineering assessment](#s0-12-public-case-configuration-review) is the available technical evidence. Lead review date and evidence reference remain unconfirmed.

| Setting | Lead disposition | Answer still needed from astronomy lead |
|---|---|---|
| UTC to TDB | PENDING | Accept or revise the conversion method, version and time inputs for the proposed instant. |
| Fixed J2000 ecliptic | PENDING | Confirm the local rotation direction and fixed obliquity, and the use of the already-ecliptic Horizons vector. |
| 0.01 degree diagnostic limit | PENDING | Accept or revise the proposed inclusive limit for the single tropical comparison. The underlying-engine limit remains 0.001 degree. |
| Differing ephemeris versions | PENDING | Specify whether to accept with documented differences, investigate or reject a different solution, and how to handle an unidentified solution. |

A dated review with a non-sensitive reference and a decision for each setting can resolve this intake. The [manifest](ephemeris-candidates.json) retains the proposed configuration.

### S0-12 dated AI technical review

The owner supplied a review dated 5 December 2026 from the ASTRO technical astronomy reviewer (AI) for Moon 301 from Earth 399 at 2025-01-01 00:00:00 UTC. These dispositions document the reviewer's technical recommendations. Accountable astronomy-lead adoption remains pending.

| Setting | AI disposition | Proposed procedure for a future authorized run |
|---|---|---|
| UTC to TDB | REVISE | Use the manifest-pinned IERS Bulletin 72 leap snapshot (expires 28 June 2027). UTC + 37 s gives TAI; TAI + 32.184 s gives expected TT 00:01:09.184. Apply Skyfield 1.53 timelib.tdb_minus_tt (USNO Circular 179 eq. 2.6) and retain both Julian-date parts through DE440s evaluation. Record actual conversion outputs. UT1 and polar motion concern Earth rotation. |
| Fixed J2000 ecliptic | ACCEPT | Convert 84381.448 arcseconds to radians. Rotate the local ICRF vector once: x'=x, y'=y cos(e)+z sin(e), z'=-y sin(e)+z cos(e). Normalize atan2(y',x') in degrees to [0,360). Verify the Horizons frame and plane labels and use its ecliptic x,y directly. |
| Diagnostic tolerance | ACCEPT | Use the shortest absolute circular separation of unrounded longitudes. Include equality at 0.01 degrees (36 arcseconds) for this tropical case and retain 0.001 degrees for the separate underlying-ephemeris check. |
| Remote solution | UNRESOLVED | Archive the exact request, complete response, retrieval timestamp, response SHA-256 and target/centre source identifiers. An identified differing solution permits a labelled cross-solution diagnostic with the same limit. Investigate any exceedance before acceptance. Preserve an unidentified response and leave acceptance unresolved. The manual lists DE441 for both bodies; the actual solution requires response evidence. |

Evidence consulted: [pinned manifest](ephemeris-candidates.json), [Skyfield 1.53 implementation](https://raw.githubusercontent.com/skyfielders/python-skyfield/1.53/skyfield/timelib.py), [IERS leap table](https://hpiers.obspm.fr/iers/bul/bulc/Leap_Second.dat), [Horizons manual](https://ssd.jpl.nasa.gov/horizons/manual.html) and the reviewer's [Horizons API v1.3 reference](https://ssd-api.jpl.nasa.gov/doc/horizons.html).

5 December 2026. Owner directed application development to proceed independently of astronomer verification. S0-12 sign-off is deferred. Public-case execution, provider/licensing approval, TC-REF-01 validation and Phase 1A approval remain open.

## JyotishGanit accuracy assessment · 9 December 2026

Owner requested an isolated, reproducible evaluation before any production engine change. JyotishGanit 0.1.7 was evaluated under its actual True Chitra Paksha, DE421, mean-node and whole-sign settings. These settings have not replaced D-01 Lahiri or resolved D-02/D-05/D-07. Required failures and unverified checks prevent the conditional production pin. The package MIT notice is retained in the evaluation bundle. Accuracy work leaves the wider deferred rights assessment and existing release gates in their recorded states. [Results and feature dispositions](../../tools/jyotishganit-evaluation/REPORT.md).
