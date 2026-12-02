# ASTRO --- Corrected Project Understanding Report for Claude

**Delivery baseline v1.3 — 2 December 2026.** One complete public launch of all 35 modules (M01–M35), including all specified advanced features, on web/PWA, Android and iPhone/iOS. Mobile uses React Native + Expo + TypeScript; web uses React/Next.js; backend uses Python/FastAPI. Internal milestones organize development only. Research-marked details require approved specifications and validation before launch. A separate macOS desktop app is not included.

**Audit baseline:** Devotional Companion App: Final Project Plan v1.3\
**Baseline date:** 2 December 2026\
**Purpose:** Replace the earlier ASTRO Project Understanding Report with
a source-faithful version. This document is an understanding and
implementation guardrail, not approval of unresolved decisions.

------------------------------------------------------------------------

## 0. Source-of-truth and interpretation rules

1.  The original **Devotional Companion App: Final Project Plan v1.3**
    is the sole product-specification authority.
2.  This corrected report is a navigation and interpretation aid. If it
    conflicts with v1.3, v1.3 wins.
3.  Do not turn a proposal, example, draft retention value, research
    note, `[VERIFY]`, `[RESEARCH]`, or unresolved decision into an
    approved requirement.
4.  Do not silently fill gaps using general knowledge. Record the gap
    and ask for an owner decision.
5.  Preserve the plan's module IDs, requirement IDs (FR/BR/AC), decision
    IDs (D-xx), module identities, and appendix references when
    discussing implementation.
6.  The plan includes representative API and data-model appendices.
    Treat them as design guidance, not a complete production contract.
7.  Distinguish:
    -   **Resolved default:** baseline to implement unless changed
        through the plan's change-request process.
    -   **Open decision:** not approved; do not choose silently.
    -   **Proposed/example value:** illustrative only unless explicitly
        approved.
    -   **Research/verification item:** requires evidence and review.
    -   **Specification gap:** the plan does not define enough detail;
        propose options, but do not decide for the owner.

## 1. Product vision and boundaries

ASTRO is a personalised daily devotional companion for web and mobile.
It recommends traditional, human-verified prayers, stotras, suktams and
mantras from classical sources. Recommendations may use birth details
(which determine Janma Raasi and Janma Nakshatra), language and approved
rules. It also presents planetary positions and movements as calculated
data. It is not a prediction or fortune-telling product.

### Target users

-   Daily practitioners.
-   Learners of Sanskrit and Tamil devotional texts.
-   Families seeking festival and vrata reminders.
-   Temple-goers seeking Panchang dates.

### In scope

One public launch covers M01–M35 and all specified capabilities on web/PWA, Android and iOS together. Internal milestones sequence implementation only. Web uses React/Next.js, mobile uses React Native + Expo + TypeScript, and the backend uses Python/FastAPI.

### Out of scope at launch

Predictions and daily horoscopes; marriage matching; Prashna; Muhurta
selection; Jaimini analysis; AI chat about astrology; live video;
forums; ritual-item marketplace.

### Dasha-specific product boundary (D-21)

Vimshottari Dasha is traditionally predictive, but ASTRO presents it
only as a calculated timeline. Labels must remain neutral; any paid tier
must be described as a "detailed calculated timeline," never as insight
into outcomes; the tradition advisor must sign off the wording. This is
a resolved product-position default, with the stated wording sign-off
requirement still to be completed.

## 2. Eight non-negotiable rules

  -----------------------------------------------------------------------
  Rule                                Required behaviour
  ----------------------------------- -----------------------------------
  R1                                  No AI-generated prayers, mantras,
                                      stotras or suktams. AI must not
                                      write, correct, complete or
                                      translate canonical text.
                                      Publication is blocked without a
                                      human-verified source record. Text
                                      is independently entered twice or
                                      diffed against two independent
                                      digital editions to catch
                                      typing/OCR errors.

  R2                                  Every published canonical text
                                      traces to a human-verified source
                                      with edition, location and
                                      reviewer. Mandatory source fields
                                      and a publication gate enforce
                                      this.

  R3                                  No predictions, fortune-telling,
                                      fear-based messaging or promised
                                      outcomes. Apply Appendix I copy
                                      review, automated phrase checks and
                                      reviewer checklist.

  R4                                  Planetary positions and Dasha dates
                                      are calculated data. Every
                                      calculated view shows convention
                                      and timestamp.

  R5                                  Canonical text is immutable.
                                      Translations and transliterations
                                      are separate, versioned records.

  R6                                  Authenticity and efficacy are
                                      separate. Never promote a remedy as
                                      a cure or require a purchase. M17
                                      has safety gating.

  R7                                  Recommendations use only approved,
                                      versioned rules with authoritative
                                      sources. Birth attributes alone
                                      never create a Parihara link.

  R8                                  User data is private, minimal and
                                      deletable; M25 and DPDP obligations
                                      apply.
  -----------------------------------------------------------------------

## 3. Technology and architecture

### Stack specified by the plan

-   Backend: Python + FastAPI, modular monolith.
-   Web: React / Next.js, installable PWA.
-   Mobile: React Native + Expo + TypeScript; Android and iOS launch with the complete web product.
-   Database: PostgreSQL.
-   Cache/queue: Redis.
-   Object storage: S3-compatible.
-   Search: PostgreSQL full-text plus trigram initially; OpenSearch if
    needed.
-   Hosting: cloud region in India, with data-residency decision D-15
    still open.

### Architecture layers

Client apps; backend; astronomical calculation engine; versioned Vedic
configuration; calendar/Panchang engine; content service; recommendation
engine; chart rendering; admin/back office; data stores; integrations.

Keep calculation, content and recommendation rules separate. Store
calculation inputs, convention version and timestamp. Version content
and rules so a user's recommendation can be traced to the version used.
Use feature flags for traditions and chart types.

### Astronomy arithmetic

The plan specifies integer milli-arc-seconds (1/1000 arc-second),
rounded half-up from ephemeris values: - One sign: 108,000,000 mas. -
One Nakshatra: 48,000,000 mas. - One Pada: 12,000,000 mas. - Full
circle: 1,296,000,000 mas. Use integer division for sign, Nakshatra and
Pada. Display truncates to whole arc-seconds so a value does not display
as the next sign's 00-00-00.

### Ephemeris route

The plan names Swiss Ephemeris (AGPL or Professional licence; the plan
records CHF 700 for six years as verified in its baseline) and a
JPL-data/MIT-library alternative requiring the project's own ayanamsha,
node and combustion code and the same reference tests. Licence route
must be resolved before M03 implementation. Do not independently
reinterpret licence compatibility or current pricing without separate
verification.

## 4. Decision register --- corrected status

### Resolved defaults (Section 4.1; change only through change request)

-   **D-01:** Lahiri (Chitrapaksha) ayanamsha; others selectable in
    settings. Tradition-advisor confirmation is noted in the
    rationale/plan.
-   **D-03:** Outer planets hidden by default; optional advanced view
    explicitly labelled as modern outer planets, not used in Vedic
    calculations.
-   **D-04:** Combustion orbs: Moon 12°, Mars 17°, Mercury 14° (12°
    retrograde), Jupiter 11°, Venus 10° (8° retrograde), Saturn 15°;
    table versioned.
-   **D-06:** Unknown birth time uses the M02 BR-02.1 day-range method.
-   **D-07:** Show Dasha start and end dates; Mahadasha year length uses
    calendar-year arithmetic (adding whole calendar years), reproducing
    TC-DASHA-01. Other conventions may be configuration variants.
-   **D-10:** Drik (Thirukanitha), Drik Tamil baseline and researched regional conventions before launch.
-   **D-19:** Complete web/PWA + Android + iOS launch under the v1.3 delivery baseline.
-   **D-21:** Neutral Dasha wording as described in Section 1.5.

**Important Sprint 0 reconciliation:** Section 6 asks the team to
"confirm" D-01, D-10 and D-19. That task must be interpreted as
validating/configuring the stated baseline and recording any required
advisor/implementation sign-off---not as silently re-opening these
resolved defaults. Any proposed change must follow change control.

### Open decisions (Section 4.2)

-   **D-02:** Mean or true node. Test both against TC-REF-01 in Sprint
    0; default mean node if inconclusive. Owner: tradition advisor.
    Needed before M03 build.
-   **D-05:** House system. Proposed whole-sign for Rasi chart,
    Sripati/Bhava Chalit optional. Proposal only; tradition advisor owns
    it. Needed before the complete launch.
-   **D-09:** Tamil transliteration convention. Language reviewers;
    needed for M12.
-   **D-11:** Payment gateway. Product/finance; complete launch.
-   **D-12:** Plans, prices and free tier. Product/business; complete launch.
-   **D-13:** Grace period and refund policy. Business/legal; complete launch.
    Account-deletion grace of seven days is proposed before account implementation, not
    approved.
-   **D-14:** Minimum age. Default in the register: under-18 only with
    verifiable parental consent. Legal owner; M01.
-   **D-15:** Data residency. Legal/engineering; infrastructure setup.
-   **D-16:** Restricted/initiation-only content policy. Tradition
    advisor; before M09 publication.
-   **D-17:** Parihara scope. Tradition advisor/product; complete launch.
-   **D-18:** Support impersonation policy. Security; M23.
-   **D-20:** Offline reading policy. Product/rights; complete launch.
-   **D-22:** Sunrise standard (upper limb or disc centre, refraction).
    Tradition advisor; M18.

**D-08:** Closed. TC-DASHA-01 discrepancy was resolved by recognising
the sample dates as end dates, not start dates.

### D-21 and stakeholder sign-off

Do not treat D-21 as a wholly undecided product direction: the register
lists it as a resolved default. However, Section 1.5 explicitly requires
stakeholders to confirm neutral labels, paid-tier description and
tradition-advisor wording sign-off. Track the actual sign-off as a
completion item; do not invent that it has happened.

## 5. Complete launch module scope

The full 35-module index in Section 5 is authoritative. Preserve the
complete launch coverage:

### Core user experience

M01 Authentication and Account; M02 User Profile and Birth Details; M03
Astronomy and Calculation Engine; M06 Raasi and Nakshatra Calculator;
M08 Prayer Recommendation Engine; M09 Prayer Library and Canonical Text;
M10 Source and Provenance Management; M11 Review and Approval Workflow;
M12 Language/Transliteration/Translation (all six interface languages); M14
minimal dashboard; M15 Reminders and Notifications; M16 Bookmarks and
Reading Progress; M20 Search; M23 content-admin portion; M24 Audit Logs;
M25 Privacy/Consent/Data Rights; M26 Security; M28 minimal Settings; M30
Testing and Validation; M31 Infrastructure/DevOps/Release; M32
Accessibility/Localisation; M34 Notification Templates; M35
Legal/Compliance Pages.

complete launch target: user signs up, enters birth details, sees
Raasi/Nakshatra with calculation basis, receives a daily approved prayer
in English or Tamil, reads it, bookmarks it and sets a reminder.

### Calculation and calendar views

M04 Planetary Positions; M05 Mahadasha list with start/end dates; M14
full dashboard; M18 Panchang (Drik baseline and researched regional conventions); M27
Support; M29 Analytics/Monitoring.

### Payments and entitlements

M21 Subscriptions/Payments and M22 Entitlements. Start only after
platform/app-store billing rules are rechecked, gateway chosen, at least
50 rights-cleared prayers are published, and subscription terms receive
legal review.

### Charts, mobile and advanced features

M07 D1 chart (North and South Indian); M17 approved Parihara items only;
M19 Festival/Vrata Calendar; native mobile apps; Antardasha detail; further vargas after research.

### Audio, languages and researched extensions

M13 Audio; Hindi, Telugu, Kannada and Malayalam; extended Dasha systems;
East, West and Sri Lankan chart layouts; regional Panchang variants.

M33 Non-Functional Requirements applies across all modules. Do not omit
modules simply because they are cross-cutting or delivered
incrementally.

## 6. Sprint 0 and critical path

Sprint 0 is about two weeks before feature work. The plan calls for: 1.
Confirm/validate the stated D-01, ephemeris licence route, D-10 and D-19
baseline. 2. Reconstruct and confirm TC-REF-01; settle D-02 by computing
Rahu under both node types. 3. Collect the other 19 reference profiles
(at least 20 total; Appendix D.6). 4. Set up repository, CI, PostgreSQL
and golden-test harness. 5. Implement pure-function integer-arithmetic
sign/Nakshatra/Pada and Vimshottari foundations; D.4 boundary tests;
TC-DASHA-01 is the first green test. 6. Appoint tradition advisor and
text reviewers; start M10 source records.

Technical dependency path: licence and conventions → M03 →
M06/M02/M05/M04 (the plan's critical-path wording should be preserved
rather than reordering dependencies without explanation). M03 blocks
M04, M05, M06 and M18. M06 is needed for Nakshatra-based M08 rules.
M09/M10/M11 form the content pipeline; M08 requires approved M09
prayers. M21 needs M22. M17 needs M08 rules engine plus
tradition-advisor gating.

The plan calls content the real critical path: sourcing 50
double-verified, rights-cleared prayers and qualified reviewers takes
months; start in Sprint 0 in parallel with engineering.

## 7. High-value module requirements that must not be lost in summaries

This is a checklist of material requirements to retain when designing or
implementing. It does not replace each module's complete FR/BR/AC text.

### M01--M03: account, birth profile and calculation foundation

-   M01: email/mobile signup, verification, age and consent, rate
    limits, generic account-enumeration-safe messages, password reset
    security, session visibility/revocation, admin/reviewer mandatory
    2FA, deletion flow. Social login (Google/Apple) is explicitly marked
    `[DECISION]` in M01 but has no D-number in the register; record as a
    genuine specification gap.
-   M02: DOB required; birth time may be KNOWN, APPROXIMATE (window) or
    UNKNOWN; place picker must return coordinates and IANA timezone;
    historical timezone offsets and optional UTC-offset override; show
    calculation-basis summary; warn about unknown-time limits; supported
    date range 1900--2100. Preserve the complete BR-02.1 day-range rules
    for UNKNOWN and APPROXIMATE cases.
-   M03: validated ephemeris, convention configuration, calculation
    reproducibility, planetary positions, ayanamsha, Ascendant,
    retrograde and combustion, integer angular storage and accuracy
    targets. Do not infer unapproved astronomical conventions.

### M04--M08: viewers and recommendation engine

-   M04: distinguish sign relation from dignity; status flags; outer
    planets hidden by default; timestamp and conventions; no predictive
    copy.
-   M05: Mahadasha list in launch; Antardasha detail at launch under the approved entitlement rules; use D-07 calendar-year arithmetic for full
    periods, but keep the balance-conversion tolerance/rounding issue
    separate.
-   M06: Janma Raasi/Nakshatra/Pada from birth Moon; Sanskrit, Tamil and
    English names at launch; Nakshatra lord/deity/symbol/Gana only where
    approved; daily Moon Nakshatra at sunrise and current instant; show
    both if it changes; boundary indicator within 1 degree; never
    replace Janma values with today's Moon.
-   M07: complete launch; D1 North/South Indian renderers; unknown birth time
    yields sign-based chart only; interpretive text out of scope; D9
    formula in BR-07.3; other vargas only after research.
-   M08: rules-based only, approved prayer IDs and current approved
    content version; rule links require authoritative sources; launch
    priority leads with weekday, deity and festival rules, while
    Raasi/Nakshatra collections ship only if sourced; FR-08.2 ranking
    and FR-08.3 reason/source/convention outputs; "Why this prayer?"
    explanation; avoid repetition; skip/save/mark already recited.

### M09--M13: content, provenance, workflow and language/audio

-   M09 has distinct content types (Mantra, Stotra, Stuti, Ashtakam,
    Kavacham, Namavali, Ashtottara Shatanamavali, Sahasranama, Dhyana
    Shloka, Sukta, Mangalashtakam, Suprabhatam, Bhajan if in scope,
    Prabandham selection, Shanti mantra, Invocation, Closing prayer,
    Parihara text gated by M17). Preserve source citation, tradition,
    recension where required, restrictions, rights status, immutable
    canonical text, stable URLs, Devanagari shaping, line breaks, font
    sizing, filters and approved-only public listing.
-   M10: source edition, publication details, exact location,
    rights/licence and provenance records.
-   M11: preserve the actual workflow states: DRAFT, SUBMITTED,
    IN_REVIEW, NEEDS_CHANGES, APPROVED, PUBLISHED, SUPERSEDED, ARCHIVED;
    REJECTED is terminal for that version. Creator cannot publish; Vedic
    texts need two independent reviewers; translations/transliterations
    approved separately; publication requires source, rights and
    approvals.
-   M12: all six interface languages at launch; Tamil transliteration convention D-09
    remains open; canonical text, transliteration and translation are
    separate records; AI must not create/correct canonical translations.
-   M13: complete launch; audio linked to a specific prayer version; text
    changes flag audio;
    performer/source/licence/usage/expiry/rights-holder metadata; no
    audio without rights record; text follow-along timestamps
    human-reviewed.

### M14--M20: daily experience, reminders, Parihara, calendar and search

-   M14: preserve the dashboard card order and complete set of dashboard cards;
    local-day recalculation; empty states; no predictive text.
-   M15: push/email/optional consent-based SMS/in-app; user-selected
    times/days; language; prayer title only in notification; snooze
    10/30 minutes; quiet hours; festival reminders opt-in; ask
    permission after first prayer read; separate marketing consent;
    respect timezone/DST; delivery acceptance target in M15.
-   M16: preserve bookmark, reading progress and favourite behaviour in
    full module specification.
-   M17: complete launch, only approved items; safety and tradition gating; no
    cure claims, required purchases or fear language; authenticity is
    distinct from efficacy.
-   M18: complete launch, Drik Tamil baseline and researched regional conventions; sunrise/sunset
    and Panchang elements; boundary times; D-22 sunrise standard open;
    one-minute reference tolerance and Appendix D.3 tests; do not imply
    Muhurta selection is in scope.
-   M19: complete launch festival/vrata calendar; convention and source-backed
    occurrences; opt-in reminders.
-   M20: complete launch search across supported content/languages; preserve
    detailed FR/AC requirements rather than assuming PostgreSQL search
    choice alone defines relevance.

### M21--M35: commerce, administration, privacy, security, operations and quality

-   M21/M22: required at launch; payment gateway/plans/refunds/grace remain
    open; payment webhook signature verification required;
    app-store/platform billing review is a launch gate.
-   M23: content admin at launch; all administrative capabilities cover
    module dependencies; D-18 support impersonation policy open. Do not assume
    every user-support/admin workflow is fully specified.
-   M24: audit events and immutable/auditable history as specified.
-   M25: data rights, consent, purpose limitation,
    access/export/correction/erasure and retention. Appendix E is
    explicitly a **draft** schedule; do not present its draft values as
    approved policy.
-   M26: security requirements including encryption, secure sessions,
    rate limits, validation and administrative controls; preserve
    complete FR/ACs.
-   M27: support/help desk complete launch.
-   M28: all specified settings/preferences at launch; convention and preference
    controls per detailed module.
-   M29: analytics/monitoring complete launch, with error monitoring already
    needed in launch.
-   M30: reference tests and evidence; all tests pass before release or
    documented exceptions approved.
-   M31: development/staging/production; CI/CD and security scans;
    feature flags; reversible migrations; versioned content/rules; daily
    full + hourly incremental backups; quarterly restore tests; on-call
    monitoring; RTO/RPO example (4h/1h) is **to confirm**.
-   M32: responsive from 360px; WCAG 2.1 AA contrast/focus/keyboard;
    screen-reader labels and chart text alternatives; dynamic text; RTL
    not required at launch; bundled Devanagari/Tamil fonts;
    locale-specific dates/numerals/times; colour not sole status signal.
-   M33: dashboard \<2s on 4G p75; cached API p95 \<500ms; fresh
    calculation \<2s; 99.5% monthly uptime target; 100k registered/10k
    daily users planning figures; accuracy and reproducibility
    requirements; India residency conditional on policy/counsel D-15;
    offline cached prayer text for paid users only where rights allow,
    D-20.
-   M34: minimum notification/email/SMS templates, all launch languages,
    neutral wording, version and owner.
-   M35: Terms, Privacy, Refund/Cancellation, Disclaimer, Content
    Sources/Attribution, Cookie, Accessibility, Contact and grievance
    details.

## 8. Reference data, tests and calculation notes

-   Appendix A contains reference Raasi/Nakshatra data, planetary
    dignity and friendship tables, Vimshottari constants and D9 mapping.
    Several values are marked `[RESEARCH]` or require
    advisor/language-reviewer confirmation. Do not treat every appendix
    table as final merely because it is printed.
-   Appendix D.1 TC-REF-01 is not a fully confirmed astronomical gold
    standard: screenshot lacks birth instant, place and ayanamsha; birth
    date is inferred around 31 March 2003; the plan says confirm against
    source chart before pass/fail. Internal consistency checks do not
    prove astronomical accuracy.
-   D.2 TC-DASHA-01: Moon 28-13-08 Aquarius / Purvabhadra Pada 3;
    balance approximately 6y 1m 19.4d versus screenshot 6y 1m 20d;
    tolerance ±1 day until balance month-length/rounding rule is pinned.
    Listed Mahadasha dates are end dates. The nine dates support D-07
    calendar-year arithmetic.
-   D.3 Panchang reference cases: mid-day Tithi change; Nakshatra change
    after midnight; Adhika Masa; Kshaya Tithi; Pradosham/Ekadashi date.
-   D.4 boundary cases include 0°, 13.333°, 29.999°/30°, 359.999°, Pada
    boundaries and display truncation.
-   D.5 engine-vs-ephemeris target 0.001°; independent software initial
    target 0.01° with differences attributed to conventions; Panchang
    boundaries target one minute.
-   D.6 at least 20 reference profiles across Tamil Nadu, Karnataka,
    Andhra Pradesh, Kerala, North India and Sri Lanka, including
    unknown-time, boundary and pre-1950 timezone cases.

### Important Dasha distinction

D-07 resolves **Mahadasha period year-length arithmetic** as
calendar-year arithmetic. It does not erase the D.2 ±1-day uncertainty
in converting the initial balance into years/months/days. Track the
balance-conversion/rounding convention as a separate implementation
clarification; do not claim that D-07 fully resolves it.

## 9. Privacy, legal and retention --- do not add unsupported legal claims

The plan cites the DPDP Act and requires privacy-by-design, age/consent
handling, data minimisation, access/export/deletion and counsel review.
D-14 and D-15 remain open. Appendix E is a draft retention schedule with
several items marked Confirm/Decide; the 30-day backup rotation is an
example, not a final retention decision.

Do not copy legal effective dates, statutory deadlines, rule
interpretations, breach-notification timelines or compliance conclusions
from the earlier Claude report as if they were stated in v1.3. If legal
research is requested, verify against current official sources and label
it separately as external legal research. The plan itself does not
establish the report's claimed "13 May 2027" effective date or its
claimed 72-hour breach-reporting deadline.

Until the age/consent flow is resolved and implemented, follow the
project owner's approved launch policy. Do not assume under-18 signup is
enabled merely because the decision register states a default
parental-consent approach; the launch gating details must be confirmed
with legal/product. (If the source plan elsewhere explicitly specifies a
temporary 18+ restriction, preserve that exact instruction.)

## 10. Genuine ambiguities and specification gaps --- corrected classification

These are not reasons to stop all work. Record an owner, decision date
and acceptance test before the affected feature is built.

### Explicitly flagged by the original plan

1.  Social login (Google/Apple) appears as `[DECISION]` in M01 but has
    no entry in Section 4.
2.  Abhijit use as a Muhurta window is a convention matter (Appendix
    A.2); it is not used in Raasi/Nakshatra/Dasha calculations.
3.  Dosha information pages in Appendix B are informational candidates
    marked `[RESEARCH]`; do not add them to complete launch by assumption.
    Appendix B says neutral definitions/source/tradition labels, no
    treatment as a problem, no fear language or remedy marketing.
4. Family profiles are required at launch; consent, limits and downgrade behavior require approved contracts.
5.  TC-REF-01 input reconstruction and source confirmation are pending.
6.  Dasha initial-balance conversion has ±1-day tolerance pending a
    pinned month-length/rounding rule; distinguish this from D-07.
7.  M13 specifies rights-cleared audio but does not settle
    contributor/commissioning model; user-uploaded audio requires an
    explicit rights and moderation decision.

### Genuine detail gaps or incompletely specified areas

-   Social login decision and exact scope.
-   SRS INT-02 specifies the minimum error envelope. Reconcile endpoint-specific codes and safe field errors against the implemented backend contract.
-   Load/performance test workload, traffic profile and remediation
    thresholds are not fully specified, although M33 gives
    performance/availability targets.
-   Disaster-recovery runbook and final RTO/RPO are not specified; M31
    gives backup cadence and quarterly restore tests, and Appendix E
    gives a draft backup-rotation example.
-   Full admin user-management and reviewer-roster workflows need
    detail; M23 lists admin endpoints/capabilities but does not fully
    define support workflows. D-18 is open.
-   Additional-language transliteration and typography conventions need
    research before complete launch.
-   Chart export requirements need file-format, dimensions/resolution
    and accessibility decisions; do not say export is wholly
    absent---the plan does mention image/PDF export in relevant module
    requirements.
-   Search relevance/ranking and multilingual query behaviour need more
    detail beyond the selected initial search technology.
-   Notification provider selection, retry/backoff and delivery
    service-level design need detail; M15 has a reminder-fire acceptance
    target, but no full provider/retry architecture.
-   Analytics vendor/hosting and privacy-safe event design need a
    decision; M29 has module requirements/metrics.
-   Payment webhook signature verification is required in Appendix F,
    but exact signing algorithm, timestamp tolerance and
    replay/idempotency controls need implementation specification.
    Appendix F also shows order idempotency in the data model.
-   API outline and data model are representative, not a complete API
    contract/schema.

### Claims in the earlier Claude report that must be corrected or qualified

-   "D-01/D-10/D-19 are unresolved": incorrect. They are Section 4.1
    resolved defaults; Sprint 0 confirmation is a baseline validation
    task.
-   "D-21 is simply closed with no remaining action": incomplete.
    Resolved wording direction, but explicit
    stakeholder/tradition-advisor sign-off is required.
-   "No backup retention schedule": overstated. Appendix E has a draft
    schedule and a 30-day backup rotation example; final policy is
    undecided.
-   "No backup/DR details": overstated. M31 specifies daily full
    backups, hourly incremental backups and quarterly restore tests;
    RTO/RPO and runbook remain gaps.
-   "Month-length rule is completely undecided": imprecise. D-07
    resolves Mahadasha period year arithmetic; D.2 still leaves initial
    balance conversion/rounding at ±1 day until pinned.
-   "Sprint 0 is launch-blocking and absolutely cannot proceed without
    every listed item": stronger than the plan's wording. The plan
    schedules these before feature work, but do not invent a formal
    release gate beyond the explicit requirements.
-   DPDP effective dates, statutory deadlines and breach-reporting
    timelines in the earlier report are external legal claims, not
    established by this project plan. Verify separately if needed.
-   Any inferred TC-REF-01 birth date, place, instant or ayanamsha must
    remain labelled inferred/unconfirmed until confirmed from the source
    chart.
-   The report's integer arithmetic explanation should say
    **milli-arc-seconds**, not simply arc-seconds, and must preserve the
    rounding-half-up input rule as well as integer divisions.
-   Do not treat a sample, recommendation or Claude-proposed default as
    owner-approved.

## 11. Content workflow --- exact safeguards

The project plan's workflow includes: 1. Researcher creates source
record (edition, page/location, rights). 2. Canonical Sanskrit text
independently entered twice or diffed against two editions. 3. Text
reviewer checks against source. 4. Second reviewer checks Vedic texts.
5. Language reviewer separately reviews transliteration and translation.
6. Tradition advisor links a prayer to recommendation rules only where
an authoritative source exists. 7. Authorised editor publishes; text
hash stored. 8. Audit log records every step. 9. Nightly checks compare
published hash with approved hash.

Do not flatten the workflow into a shorter state machine. Preserve all
states and role separation in M11. Creator cannot publish. Rights are a
publication gate. Canonical text is never silently edited; corrections
create a new version through review.

## 12. System behaviour to preserve

-   Onboarding: account and consent → language → DOB/time/place → time
    zone/offset → calculation → show calculation basis.
-   Recommendation: evaluate approved rules and return prayer ID,
    content version, reason code, source reference and convention;
    expose "Why this prayer?"; support skip/save/already recited.
-   Astronomy: use selected ephemeris/conventions; preserve calculation
    inputs/configuration/version/timestamp for reproducibility.
-   Raasi/Nakshatra: integer arithmetic from sidereal Moon longitude;
    Janma values distinct from today's Moon.
-   Dasha: show calculated balance and start/end Mahadasha dates;
    neutral labels; Antardasha entitlement as specified.
-   Panchang: Tithi, Vara, Nakshatra, Yoga, Karana and boundary times;
    Drik Tamil baseline and specified regional conventions validated before launch; sunrise standard D-22 remains
    open.
-   Content: approved source-backed canonical records and separately
    approved translations/transliterations.
-   Privacy/security: minimal data, access/export/deletion, role
    controls, audit and secure authentication.

Any detailed workflow in the previous Claude report that is not directly
supported by v1.3 must be labelled as a proposed design, not as a
requirement.

## 13. Instructions to Claude before coding

Before generating code: 1. Re-read the current v1.3 plan, including
every module and all appendices. 2. Treat this corrected report as a
navigation aid only. 3. Produce a traceability matrix mapping every FR,
BR and AC to proposed components, API, data entities and tests. 4.
Produce a decision register with status exactly matching Section 4; do
not mark D-01/D-10/D-19 open. 5. List unresolved questions and
specification gaps separately from requirements. 6. Do not choose values
for D-02, D-05, D-09, D-11 through D-18, D-20 or D-22 without owner
approval. 7. Keep D-07 calendar-year arithmetic distinct from D.2
initial-balance conversion tolerance. 8. Do not claim legal compliance
or copy unverified legal dates/deadlines; flag for counsel and
official-source verification. 9. Do not create or modify canonical
prayers, translations or transliterations with AI. 10. Do not start
implementation until the user explicitly authorises the next task. When
authorised, work incrementally, test against acceptance criteria and
report any assumption before relying on it.

## 14. Immediate next deliverables Claude should prepare (no coding)

1.  A source-traceability matrix for all 35 modules, with each FR/BR/AC
    accounted for.
2.  A corrected decision register with owner, status, due milestone and
    evidence required.
3.  A gap/ambiguity register with impact, recommended options (clearly
    labelled proposals), owner and decision deadline.
4.  A Sprint 0 checklist with deliverables and pass/fail evidence,
    preserving the resolved-default distinction.
5.  A risk register that separates source-stated risks from Claude's own
    engineering risk analysis.
6.  A list of contradictions or apparent inconsistencies in v1.3 itself
    for the product owner to decide---never silently reconcile them.

**End of corrected report.**
