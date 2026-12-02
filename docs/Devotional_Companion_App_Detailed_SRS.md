# Astro Project — Devotional Companion App
# Software Requirements Specification (SRS)

**SRS version:** 1.1 — consolidated delivery baseline; open decisions retained  
**Prepared:** 29 November 2026; revised 2 December 2026  
**Source baseline:** *Devotional Companion App: Final Project Plan*, version 1.3, revised 2 December 2026  
**Platforms:** web/PWA, Android and iPhone/iOS in one complete public launch.
**Status:** Requirements specification, not an approved implementation or a certification of legal compliance.

Owner clarification, 2 December 2026. The complete public launch is scheduled for **14 January 2027**. Complete implementation and release acceptance before that date. Mobile calculations run on the ASTRO server. The ephemeris library and numerical data stay on ASTRO infrastructure; mobile users receive calculated results. Separate customers receive user access to the ASTRO service only.

## Contents

1. Document control and requirement interpretation
2. Product purpose, scope and architecture
3. Stakeholders, roles and permissions
4. Release scope and dependencies
5. End-to-end use cases
6. Detailed functional requirements: M01–M35
7. Supplemental implementation requirements and module acceptance matrix
8. Calculation contracts and uncertainty handling
9. Data specification and integrity constraints
10. External interfaces and API contracts
11. State transitions and asynchronous operations
12. Security, privacy and operational requirements
13. Non-functional verification plan
14. Decision and discrepancy register
15. Test strategy, traceability and release acceptance
16. Source appendices A–L

## 1. Document control and requirement interpretation

### 1.1 Purpose and audience

This document specifies what the Devotional Companion App shall do, its boundaries, the data it shall protect, the conditions under which content may be published, and how its behavior shall be accepted. It is intended for product owners, developers, designers, QA engineers, astronomy specialists, tradition advisors, language and text reviewers, security staff, and legal/finance reviewers. The project name is Astro; this does not refer to the Astro web framework.

The current uploaded plan is authoritative. Earlier project conversations, commercial proposals, or broader astrology feature lists do not add requirements to this baseline. A coding assistant may use this document to develop the application, but it must not resolve marked decisions by inventing business policies, canonical texts, authoritative sources, or test data.

### 1.2 Requirement classes and precedence

| Marker | Meaning | Implementation treatment |
| --- | --- | --- |
| FR-xx.n | Functional requirement inherited from source module Mxx | Required before the complete launch, subject to explicit decisions |
| BR-xx.n | Inherited business rule | Enforced by the backend as well as relevant UI |
| AC-xx.n | Inherited acceptance criterion | Preserve traceability in QA evidence |
| R1–R8 | Non-negotiable product rules | Apply to all releases and every user-facing channel |
| SUP-xx | Added implementation detail for Mxx | Proposed clarification; review before baselining |
| INT / DATA / OPS / CALC / SEC / NFR / QA | Supplemental cross-cutting requirement | Proposed unless explicitly restating the plan |
| D-xx | Source decision identifier | Preserve source status; do not silently close |
| GAP-xx | Contradiction or missing contract found during SRS preparation | Owner must resolve by the stated release gate |

“Shall” is mandatory within the approved scope. “Should” is recommended. “May” is optional. Examples, proposed numbers, draft retention periods and unverified reference data are not approved defaults. Source FR/BR entries phrased as imperative fragments are interpreted as “the system shall”. This does not turn source examples or unresolved decisions into mandatory values.

All M01–M35 requirements, business rules, edge cases, data notes and acceptance criteria are retained below. The source appendices are retained for traceability. Supplemental requirements expand failure handling, interfaces and verification; they are proposals where the plan is silent. When requirements conflict, use Section 14 and obtain a recorded resolution before dependent implementation. Retained text is not evidence that a contradiction has been resolved.

### 1.3 Evidence and verification limits

This SRS was derived from the supplied plan; no application, calculation engine or external reference dataset has been tested. The source's labels such as VERIFIED, including legal dates, licence prices and platform billing statements, are historical assertions in that plan, not new independent verification in this SRS. Do not rely on those statements as current legal advice or purchasing terms. Legal obligations, licence terms and platform billing must be checked against applicable primary sources at their release gates. This specification intentionally uses a legal-obligations register rather than certifying the source's commencement dates or blanket breach deadline.

The research document referenced in Appendix J and the original screenshot/reference chart were not supplied with this request. Their contents have not been inferred. TC-REF-01 is provisional; the inferred birth date cannot certify astronomical correctness.

### 1.4 Change control

Each change request shall identify the affected requirement IDs, reason, source evidence, data migration, API impact, affected release, security/privacy impact, tests and approvers. Approved convention or content changes shall create a new version rather than overwrite historical calculation or content evidence. Product owns scope; qualified reviewers own text approvals; the tradition advisor owns tradition-specific rules; engineering and QA own technical verification; legal and finance own applicable policy decisions.

## 2. Product purpose, scope and architecture

The product is a daily devotional companion. Its core journey is: create an account, optionally complete birth details for personalized calculations, receive an approved daily prayer, read the verified text with approved language aids, bookmark it and set a reminder. Planetary and Dasha features display calculations with their basis. The system does not predict personal outcomes.

A user without a complete birth profile shall still receive the approved general collection. Birth details are required for the corresponding birth calculations, not for reading general devotional content. This interpretation connects M02's calculation inputs with M08's incomplete-profile fallback.

The following source sections define the vision, non-negotiable rules, vocabulary and chosen architecture:

### 1. Product Vision and Non-Negotiable Rules

#### 1.1 Vision

A personalised daily devotional companion for web and mobile. It recommends prayers, stotras, suktams and mantras that are traditional, human-verified and drawn from classical sources. Recommendations use the user's birth details (which fix Raasi and Nakshatra) and chosen language. The app also shows planetary positions and movements as calculated data. It never makes predictions.

#### 1.2 Non-Negotiable Rules

| # | Rule | Enforcement |
| --- | --- | --- |
| R1 | No AI-generated prayers, mantras, stotras or suktams. AI must not write, correct, complete or translate canonical text. | Publish blocked without a human-verified source record. Text entered twice independently or diffed against two independent digital editions to catch typing and OCR errors. |
| R2 | Every published canonical text traces to a human-verified source with edition, location and reviewer. | Mandatory source fields; publish gate. |
| R3 | No predictions, fortune-telling, fear-based messaging, or promised outcomes. | Copy review (Appendix I); automated phrase checks; reviewer checklist. |
| R4 | Planetary positions and Dasha dates are shown as calculated data, with convention and timestamp. | Every calculated view shows both. |
| R5 | Canonical text is never modified. Translations and transliterations are separate versioned records. | Data model separation. |
| R6 | Authenticity of a prayer and any claim of efficacy are separate. The app never promotes a remedy as a cure or requires a purchase. | M17 safety gating. |
| R7 | Recommendations come only from approved rules, each with an authoritative source. Birth attributes alone never create a parihara link. | Rules are admin-approved and versioned. |
| R8 | User data is private, minimal and deletable. | M25; DPDP Act. |

#### 1.3 Target Users

Daily practitioners; learners of Sanskrit and Tamil devotional texts; families wanting festival and vrata reminders; temple-goers wanting Panchang dates.

#### 1.4 Scope Boundaries

**In scope:** prayer library, personalised recommendations, Raasi and Nakshatra, planetary positions, Vimshottari Dasha viewer, Panchang basics, admin content pipeline, accounts, and (complete launch) payments.

**Out of scope at launch:** predictions and daily horoscopes, marriage matching, Prashna, Muhurta selection, Jaimini analysis, AI chat about astrology, live video, forums, a ritual-item marketplace.

#### 1.5 Product Position on Dasha and R3 \[DECISION D-21\]

Vimshottari Dasha is a predictive technique in traditional use. This app presents it only as a calculated timeline. Stakeholders confirm that (a) labels stay neutral, (b) the paid tier is described as "detailed calculated timeline", never as insight into outcomes, and (c) the tradition advisor signs off the wording.

### 2. Glossary

| Term | Meaning in this product |
| --- | --- |
| Raasi / Rashi | One of 12 sidereal signs. Janma Raasi is the Moon's sign at birth. |
| Nakshatra | One of 27 lunar mansions, each 13°20' (13.3333°). |
| Pada | A quarter of a Nakshatra, 3°20' (3.3333°). |
| Graha | Planet. Navagraha: Surya, Chandra, Mangala, Budha, Guru, Shukra, Shani, Rahu, Ketu. |
| Lagna | Sign rising on the eastern horizon at birth time and place. |
| Bhava | House (12 per chart). |
| Varga | Divisional chart derived from D1 (for example D9 Navamsa). |
| Ayanamsha | Offset between tropical and sidereal zodiacs. |
| Sidereal (Nirayana) | Star-fixed zodiac. Used for Raasi and Nakshatra. |
| Tropical (Sayana) | Season-fixed zodiac. Not used for Raasi or Nakshatra here. |
| Panchang | Tithi, Vara, Nakshatra, Yoga, Karana. |
| Tithi | Lunar day (30 per lunar month). |
| Yoga (Panchang) | Combined Sun and Moon longitude, one of 27. Not a planetary yoga. |
| Karana | Half a Tithi. |
| Vimshottari Dasha | 120-year planetary period system from the Moon's Nakshatra at birth. |
| Mahadasha / Antardasha | Major period / sub-period (Bhukti). |
| Combust, Retrograde, Direct, Eclipse | Status flags C, R, D, E. Eclipse is shown only where supported. |
| Parihara | Traditional remedial worship, gated by M17. |
| Stotra, Stuti, Ashtakam, Kavacham, Sahasranama | Distinct content types. |
| Sukta | Vedic hymn from a Samhita. |
| Sampradaya | A lineage with its own liturgy. |
| Canonical text | Verified text for a specific edition and recension. |
| Human-verified | Checked against a source by a qualified reviewer, with a record. |
| Vakya / Thirukanitha (Drik) Panchangam | Two Tamil calculation traditions: formula-based (Vakya) and astronomical (Drik). Results can differ by hours and occasionally by festival day. |

### 3. System Architecture

#### 3.1 Layers

1. **Client apps:** responsive web/installable PWA and React Native + Expo Android/iOS apps for one complete launch (D-19).
2. **Backend:** auth, business logic, rules engine, notifications; payments from complete launch.
3. **Astronomical calculation engine:** Sun, Moon, planets, ayanamsha, Ascendant, retrograde, combustion, backed by a validated ephemeris. Swiss Ephemeris is dual-licensed (AGPL, or Professional licence at CHF 700 for 6 years **\[VERIFIED\]**). A closed-source network service needs the Professional licence. The alternative is JPL data through an MIT-licensed library with the project's own ayanamsha, node and combustion code; it must pass the same reference tests.
4. **Vedic configuration engine:** conventions as versioned data.
5. **Calendar and Panchang engine.**
6. **Content service:** prayers, sources, translations, audio, versions.
7. **Recommendation engine.**
8. **Chart rendering:** North, South, East, West and Sri Lankan layouts, with required research and validation before launch.
9. **Admin and back office.**
10. **Data stores:** relational DB, object storage, cache, search index.
11. **Integrations:** email, SMS, push, analytics, monitoring; payments from complete launch.

#### 3.2 Principles

- Calculation is separate from content and from recommendation rules.
- Every calculated output stores inputs, convention version and timestamp.
- Content and rules are versioned. Users see the version they were recommended under.
- Feature flags control rollout of traditions and chart types.
- **Angular arithmetic uses integers.** Store longitude as integer milli-arc-seconds (1/1000 of an arc-second), rounded half up from the ephemeris value. One sign = 108,000,000; one Nakshatra = 48,000,000; one Pada = 12,000,000; full circle = 1,296,000,000. Sign, Nakshatra and Pada come from integer division, so boundary values cannot flip because of floating-point error. Display truncates to whole arc-seconds so a value never shows as the next sign's 00-00-00.

#### 3.3 Technology Decisions \[RESOLVED unless stated\]

| Concern | Choice | Notes |
| --- | --- | --- |
| Backend | Python (FastAPI), modular monolith | Fits astronomy libraries and about 10,000 daily users. Microservices are unnecessary. |
| Web | React / Next.js, installable PWA | SEO for library pages. |
| Mobile | React Native + Expo + TypeScript for Android and iOS (D-19) | Required for the single complete launch; platform-specific QA, signing and store readiness required. |
| Database | PostgreSQL | Relational content and audit. |
| Cache / queue | Redis; job queue | Notifications, bulk calculation. |
| Object storage | S3-compatible | Audio, scans, images. |
| Search | PostgreSQL full-text plus trigram first; OpenSearch if needed | Must handle Devanagari, Tamil and transliteration. |
| Hosting | Cloud region in India | Data-residency question D-15. |


## 3. Stakeholders, roles and permissions

All permissions shall be enforced server-side. Roles may be combined only where separation-of-duties constraints still hold. Owning an admin role does not by itself satisfy a qualified text-reviewer requirement.

| Role | Allowed responsibilities | Explicit restrictions |
| --- | --- | --- |
| Visitor | Browse public published material and legal/help pages where enabled | No private profile, paid or restricted data |
| Registered adult user | Manage own profile, preferences, readings, reminders and account | No other user's data or administrative mutation |
| Premium user, launch | Registered-user actions plus currently entitled features | Subscription does not grant reviewer or initiation authority |
| Researcher | Create source records, metadata and draft text; submit evidence | Cannot approve own submission or publish own creation |
| Qualified text reviewer | Review assigned texts within recorded qualifications | Cannot review own submission; mandatory second factor |
| Second reviewer | Independently review applicable Vedic/tradition-specific texts | Must differ from researcher and first reviewer |
| Language reviewer | Review translation, transliteration and interface localization | Cannot replace or silently alter canonical text |
| Tradition advisor | Approve sourced rules, conventions and parihara gates | Must not approve unsourced outcome claims |
| Authorized editor | Publish versions with all required approvals | Cannot publish a version they created or bypass gates |
| Support | Manage tickets; minimum permitted account information | No canonical-text change; sensitive access requires recorded reason |
| Finance | Orders, reconciliation, invoices and approved refunds | No prayer editing or unnecessary birth-data access |
| Administrator | Assign roles, settings and feature flags | No password visibility; 2FA and audit required |
| Audit role | Read/export permitted audit evidence | Cannot alter or delete audit entries |
| Background service | Scoped scheduled calculation, delivery, cleanup and reconciliation | No human review or publication authority |

**Permission acceptance:** For every protected resource, QA shall test an authorized user, an authenticated user with the wrong role, an unauthenticated caller, and a caller substituting another user's object ID. Every prohibited request shall fail without returning protected data.

## 4. Release scope and dependencies

One public release shall include all M01–M35 and all specified capabilities. Web/PWA, Android and iOS shall be ready together. React Native + Expo + TypeScript is the mobile stack; React/Next.js and FastAPI remain the web and backend stacks. Internal milestones do not authorize partial public releases.

| Workstream | Required launch coverage | Dependency / accountable role |
| --- | --- | --- |
| Foundation | Repository, CI, infrastructure, validated arithmetic and reference fixtures | Engineering; tradition advisor for conventions |
| Devotional experience | Accounts, profiles, recommendations, verified library, bookmarks, reminders and search | Product/content leads; approved rights and reviews |
| Calculation and calendar | Planetary positions, Mahadasha/Antardasha, charts, festivals, Panchang and specified regional extensions | Engineering/tradition advisor; independent reference validation |
| Advanced capabilities | Family profiles, approved Parihara, exports, audio and rights-permitted offline reading | Product/content/security leads; consent and rights decisions |
| Languages | English, Tamil, Hindi, Telugu, Kannada and Malayalam interface/reviewed language aids; source scripts preserved | Language reviewers; canonical text never generated or auto-translated |
| Commerce | Payments, subscriptions, entitlements, refunds, invoices and specified currency/coupon features | Product/finance/legal; store billing, gateway and policy review |
| Operations | All admin, privacy, security, accessibility, support and operational requirements | Engineering/QA/security/legal; evidence and sign-offs |

Research-marked extensions remain required scope whose exact specification and acceptance criteria must be resolved before implementation and launch. No unspecified algorithm, language content, legal approval or reference evidence is inferred. Sprint 0 remains an internal foundation milestone. Deployment and store publication require the applicable release authorization.
## 5. Module Index

| ID | Module | Priority | Delivery |
| --- | --- | --- | --- |
| M01 | Authentication and Account | Must | Complete launch |
| M02 | User Profile and Birth Details | Must | Complete launch |
| M03 | Astronomy and Calculation Engine | Must | Complete launch |
| M04 | Planetary Positions Viewer | Must | Complete launch |
| M05 | Vimshottari Dasha (Mahadasha list; Antardasha at launch) | Must | Complete launch |
| M06 | Raasi and Nakshatra Calculator | Must | Complete launch |
| M07 | Birth Chart and Divisional Charts | Must | Complete launch |
| M08 | Prayer Recommendation Engine | Must | Complete launch |
| M09 | Prayer Library and Canonical Text | Must | Complete launch |
| M10 | Source and Provenance Management | Must | Complete launch |
| M11 | Review and Approval Workflow | Must | Complete launch |
| M12 | Language, Transliteration, Translation | Must | Complete launch |
| M13 | Audio Recitation | Must | Complete launch |
| M14 | Home Dashboard | Must | Complete launch |
| M15 | Reminders and Notifications | Must | Complete launch |
| M16 | Bookmarks and Reading Progress | Must | Complete launch |
| M17 | Parihara Module | Must | Complete launch |
| M18 | Panchang and Muhurta Display | Must | Complete launch |
| M19 | Festival and Vrata Calendar | Must | Complete launch |
| M20 | Search | Must | Complete launch |
| M21 | Subscriptions and Payments | Must | Complete launch |
| M22 | Entitlements | Must | Complete launch |
| M23 | Admin Dashboard | Must | Complete launch |
| M24 | Audit Logs | Must | Complete launch |
| M25 | Privacy, Consent, Data Rights | Must | Complete launch |
| M26 | Security | Must | Complete launch |
| M27 | Support and Help Desk | Must | Complete launch |
| M28 | Settings and Preferences | Must | Complete launch |
| M29 | Analytics and Monitoring | Must | Complete launch |
| M30 | Testing and Validation | Must | Complete launch |
| M31 | Infrastructure, DevOps, Release | Must | Complete launch |
| M32 | Accessibility and Localisation | Must | Complete launch |
| M33 | Non-Functional Requirements | Must | Complete launch |
| M34 | Notification Templates | Must | Complete launch |
| M35 | Legal and Compliance Pages | Must | Complete launch |


## 5. End-to-end use cases

| ID | Actor and trigger | Preconditions | Success path | Alternate / failure path | Trace |
| --- | --- | --- | --- | --- | --- |
| UC-01 | Adult creates account | Approved terms/privacy available | Select language, declare age, enter contact/credential, consent, verify contact as required, enter account | Invalid input, duplicate contact and throttling use safe messages; under-18 flow unavailable in launch | M01, M25, M34 |
| UC-02 | User resets password | Account recovery channel available | Request reset, receive valid link, set password, invalidate sessions, notify | Generic request response; expired/used token cannot reset; retries limited | M01, M26 |
| UC-03 | User enters birth details | Signed in; date/place validation available | Save input and time certainty, resolve historical offset, calculate, show basis | Ambiguous local time prompts offset choice; unknown time produces candidates; engine failure never becomes fabricated data | M02, M03, M06 |
| UC-04 | User opens today's prayer | Published general collection exists | Determine local date and preferences, evaluate approved rules, return primary plus optional prayers and explanation | Incomplete profile or no eligible rule uses approved fallback; no approved fallback gives honest empty state | M08, M09, M14 |
| UC-05 | User reads and saves | Prayer is visible and permitted | Display canonical version, optional approved language aids, source; save bookmark/progress | Withdrawn content shows availability notice; absent translation does not invoke machine translation | M09, M12, M16 |
| UC-06 | User schedules reminder | First reading completed; channel permission/consent | Choose time/days, persist reminder, schedule, deliver title-only content | Permission denied leaves in-app status; opt-out invalidates queued work; delivery failure recorded | M15, M34 |
| UC-07 | Researcher submits prayer | Source and rights record exist | Independent text verification, submit, qualified review, second review where required, language review, editor publish | Mismatch, missing source, insufficient rights or self-approval blocks transition | M09–M11, M24 |
| UC-08 | User views planetary/Dasha data | Feature prerequisites satisfied; usable input | Select date or birth context, calculate, display neutral data and convention | Unknown birth time hides unsupported Lagna/house data and exposes uncertainty; out-of-range input rejected | M03–M06 |
| UC-09 | User opens Panchang | Supported region/convention/place configured | Compute local-day segments, display transitions and method/source | No sunrise yields unavailable dependent windows; unsupported tradition cannot silently use another | M18 |
| UC-10 | User subscribes | launch gates satisfied; verified contact | Create order, gateway checkout, verify signed webhook, activate entitlement, invoice | Redirect alone never grants access; duplicate/out-of-order event handled; pending reconciled | M21, M22 |
| UC-11 | User cancels / requests refund | Own active subscription or eligible payment | Cancel renewal, retain access to policy-defined end; approved refund changes ledger and access | Provider failure stays pending with reconciliation; replay cannot duplicate refund | M21–M24 |
| UC-12 | User deletes account | Recent identity confirmation | Confirm request, cancel renewal where applicable, wait configured grace, erase/minimize data and record completion | Cancellation failure or lawful retention handled explicitly; restored backup reapplies deletion ledger | M01, M21, M25 |
| UC-13 | User reports content error | Public content or support form available | Create ticket identifying prayer/version; route to reviewer; correction creates new version | User suggestion never directly changes published text | M11, M27 |

## 6. Detailed functional requirements — source baseline

### M01. Authentication and Account

**Purpose.** Secure sign-up, login, sessions and account recovery. **Scope.** Email and mobile sign-up, OTP verification, login, logout, password reset and change, account deletion request, optional social login (Google, Apple) \[DECISION\].

**Sign-up**

- FR-01.1 Collect full name, email or mobile (at least one), password or passwordless option, display language, consent checkboxes (Terms, Privacy, optional marketing) and the age declaration required by M25.
- FR-01.2 Verify email and/or mobile before any paid action.
- FR-01.3 Reject disposable email domains where configured.
- FR-01.4 Rate-limit sign-up per IP and device.

**Login**

- FR-01.5 Email/password or mobile OTP login.
- FR-01.6 Throttle or lock after repeated failures (for example 5 in 15 minutes) with a notification.
- FR-01.7 Generic error messages to avoid account enumeration.
- FR-01.8 Two-factor authentication (TOTP preferred, SMS fallback) is **mandatory for admin and reviewer accounts** and optional for ordinary users.

**Password reset**

- FR-01.9 "Forgot password" asks for email or mobile and always shows the same confirmation whether or not the account exists.
- FR-01.10 Reset token: random, at least 128 bits, single-use, expires in 30 minutes.
- FR-01.11 Store only a hash of the token.
- FR-01.12 After reset, invalidate all sessions and refresh tokens and send a confirmation.
- FR-01.13 Password policy: minimum 8 characters, not in a breached-password list, not equal to email or name.
- FR-01.14 Rate limit: 3 requests per hour per account, 10 per hour per IP.
- FR-01.15 Reset page opens in the user's selected language.
- FR-01.16 Password change while logged in requires the current password.

**Sessions**

- FR-01.17 Access token about 15 minutes. Refresh token rotated on each use.
- FR-01.18 Users can view and revoke sessions by device and approximate location.
- FR-01.19 Idle timeout for admin sessions (for example 30 minutes).

**Account deletion**

- FR-01.20 Deletion request is confirmed by email or OTP, followed by a grace period (D-13; 7 days proposed), then permanent deletion of personal data. Payment records are kept in minimised form as the law requires.
- FR-01.21 Anonymised analytics and audit entries are retained as permitted.

**Business rules.** BR-01.1 A subscription on a deleted account is cancelled first (M21). BR-01.2 Social-login users without a password can set one through the reset flow.

**Data.** User, Credential (hashed), VerificationToken (hashed), Session, RefreshToken, LoginAttempt, ConsentRecord.

**Edge cases.** Email changed while a reset is pending: invalidate pending tokens. Mobile number reused after deletion: block until the grace period ends. Reset requested from a locked account: allowed, and clears the lock after success. Poor network: OTP resend with a 60-second cooldown.

**Acceptance.** AC-01.1 Reset email arrives within 2 minutes in 95% of cases. AC-01.2 Expired or used link gives a clear message and offers a new request. AC-01.3 After reset, old sessions are rejected on the next API call. AC-01.4 No response reveals whether an email is registered. AC-01.5 Admin and reviewer accounts cannot log in without a second factor.

### M02. User Profile and Birth Details

**Purpose.** Collect the birth information that drives Raasi, Nakshatra, planetary positions and recommendations. Family profiles arrive at the complete launch.

- FR-02.1 Required: date of birth. Optional but recommended: birth time.
- FR-02.2 Birth time status: `KNOWN`, `APPROXIMATE` (for example "morning", stored as a start and end window), `UNKNOWN`.
- FR-02.3 Birthplace: searchable picker returning latitude, longitude and an IANA time zone ID. Free text only with manual coordinate confirmation.
- FR-02.4 Store a canonical Place record (name in English and regional scripts, country, state, latitude, longitude, time zone ID).
- FR-02.5 Historical offsets use IANA tz history. Data before about 1950, especially for former princely states and Sri Lanka, can be unreliable, and before 1906 many places used local mean time. The user may override the UTC offset; the override is recorded.
- FR-02.6 Daylight saving applies where it applied historically. India used it during the Second World War and reportedly briefly in 1962, 1965 and 1971 **\[VERIFY\]** against IANA data for every supported date. It is not used in recent decades.
- FR-02.7 Show a "Calculation basis" summary: place, coordinates, time zone and offset used, ayanamsha, house system, node type, engine version.
- FR-02.8 Warn when birth time is unknown: Lagna, houses and D9 are unavailable, and Nakshatra and Dasha may be uncertain.
- FR-02.9 Validation: hour 0 to 23, minute 0 to 59, date not in the future, year within the supported range (1900 to 2100).
- FR-02.10 Convention is set per profile or inherited from the default (M28).

**BR-02.1 Unknown birth time.** The Moon moves about 13 degrees a day, roughly one Nakshatra, so a wrong time can change the Nakshatra and shift the Dasha balance by years. The engine therefore:

- [ ] Calculates the Moon's sidereal longitude at the start and end of the local birth date (for `APPROXIMATE`, the stated window).
- [ ] If the whole range lies within one Raasi, shows it as certain. Otherwise shows the candidate Raasis and says the Raasi depends on birth time.
- [ ] Does the same for Nakshatra and Pada. Pada is almost always uncertain over a full day.
- [ ] Shows a single Dasha timeline only if the whole range lies within one Nakshatra, with the balance shown as a range. Otherwise it shows candidates and asks for a time.
- [ ] Uses the middle of the range only when the user explicitly asks for an approximate result, and labels everything "approximate".

BR-02.2 When the entered time is within 2 hours of a Nakshatra or Pada change of the Moon, show the boundary risk. BR-02.3 Profile edits trigger recalculation; old results stay in history with their inputs. BR-02.4 A profile for another person cannot be merged with the primary user's profile.

**Data.** Profile (user\_id, dob, birth\_time, birth\_time\_status, window\_start, window\_end, place\_id, utc\_offset\_override, convention\_set\_id), Place (name\_i18n, lat, lon, tz\_id), CalculationRun (id, profile\_id, inputs\_haTsh, outputs, engine\_version, timestamp).

**Edge cases.** Same place name in different states: require state selection. Coordinates out of range: reject. Born abroad: user selects the place of birth and the app converts from local time there. Dates before the supported range: clear message.

**Acceptance.** AC-02.1 A complete profile returns Raasi and Nakshatra within 2 seconds. AC-02.2 Calculation basis shown with each result. AC-02.3 Editing birth time updates results and keeps a history entry. AC-02.4 For unknown time on a date when the Moon changes Nakshatra, the app shows both candidates and no single Dasha.

### M03. Astronomy and Calculation Engine

**Purpose.** Accurate astronomical values for all modules under a documented, versioned configuration. **Scope.** Sun, Moon and planetary longitudes, latitudes and speeds; ayanamsha; sidereal and tropical conversion; Ascendant and houses; sunrise, sunset, moonrise, moonset; retrograde and combustion; Julian Day and time-zone conversion.

- FR-03.1 Input: UTC instant, latitude, longitude, time zone ID (display), configuration ID.
- FR-03.2 Calculates Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, and Rahu and Ketu as lunar nodes (mean or true, D-02).
- FR-03.3 Uranus, Neptune and Pluto only for the optional Western-style view; never used in Raasi, Nakshatra, Dasha or dignity logic.
- FR-03.4 Ayanamsha default Lahiri (D-01), configurable from a supported list. The value used is shown on screen.
- FR-03.5 Sidereal longitude = tropical longitude minus ayanamsha, normalised to 0 to 360 degrees.
- FR-03.6 Display: sign, degrees, minutes, seconds (for example 14-50-59 Taurus), truncated. Sign index from integer division (see 3.2).
- FR-03.7 Speed in degrees per day. Mars, Mercury, Jupiter, Venus and Saturn are retrograde when speed is negative. The Sun and Moon are never retrograde. Rahu and Ketu follow BR-04.3.
- FR-03.8 A planet is combust when within its orb from the Sun (D-04). The orb table version is stored.
- FR-03.9 Ascendant from local sidereal time and latitude. House system per D-05.
- FR-03.10 Sunrise and sunset use a documented standard (D-22), shown with Panchang results.
- FR-03.11 Moonrise and moonset for the day.
- FR-03.12 Supported range 1900 to 2100.
- FR-03.13 Every result includes engine version, ephemeris version and configuration ID.
- FR-03.14 **Caching.** Birth-data results are stored by exact instant. Position calculations are not cached. Only Panchang day results are cached. Any display bin must keep Moon error below 1 arc-second (the Moon moves about 0.55 arc-seconds a second, so bins must be 1 second or finer).
- FR-03.15 Sign, Nakshatra and Pada use integer milli-arc-seconds (3.2).

**Business rules.** BR-03.1 Conventions are data, not code; a change creates a new version and old results stay reproducible. BR-03.2 Internal precision 0.0001 degrees or better, displayed to whole seconds. BR-03.3 No prediction logic lives here.

**Data.** ConventionSet (id, ayanamsha, house\_system, combustion\_orbs\_json, node\_type, version, effective\_from), EphemerisVersion, CalcCache (Panchang only).

**Edge cases.** Polar regions: Ascendant unreliable, show a warning. Leap seconds and time-zone changes: convert from UTC. No sunrise: show "No sunrise". Planet at an exact sign boundary: decide the sign from the unrounded value.

**Dependencies.** Ephemeris licence confirmed (launch-blocking); reference dataset (Appendix D).

**Acceptance.** AC-03.1 Output matches the underlying ephemeris within 0.001 degrees, **and** matches JPL Horizons (after ayanamsha conversion) and at least two independent Kundli programs within the tolerance documented per program (initial target 0.01 degrees, with differences attributed to ayanamsha or node conventions). AC-03.2 Every output includes convention version and calculation timestamp. AC-03.3 Unit tests cover all nine Grahas, ayanamsha switching and time-zone conversion.

### M04. Planetary Positions Viewer

**Purpose.** Show current and birth-time planetary positions with movement and status. No prediction.

**Reference design.** A table with columns: Planet, C (combust), R/D (retrograde or direct), Rashi, Longitude (sign-relative d-m-s), Nakshatra, Pada, Relation. Footnote: C combust, D direct, R retrograde, E eclipse. Sample data is in Appendix D.1.

- FR-04.1 Row order: Asc, Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu, Ketu, then outer planets if enabled.
- FR-04.2 Row detail: exact calculation instant, speed, dignity, sign lord, Nakshatra lord and deity.
- FR-04.3 Date picker across the supported range, default "Now".
- FR-04.4 Birth-time tab (needs M02 birth time; if unknown, show a date-only view with the BR-02.1 note).
- FR-04.5 Sidereal (default) and tropical toggle.
- FR-04.6 Movement summary in neutral wording, for example "Jupiter is retrograde until \[date\]". Never "will bring".
- FR-04.7 Footnote legend always visible.
- FR-04.8 Timestamp: "Calculated for \[date\], \[time\] IST, Lahiri ayanamsha."
- FR-04.9 Retrograde and combust rows use shading plus a symbol and a text label.
- FR-04.10 Export as PDF or image (complete launch).

**Business rules**

- BR-04.1 **Two columns, not one.** The screenshot's "Relation" column mixes friendship and dignity (Mercury "Debilitated", Jupiter "Exalted"). Split into "Sign relation" (Friendly, Neutral, Enemy relative to the sign lord, per Appendix A.5) and "Dignity" (Exalted, Debilitated, Own, Moolatrikona).
- BR-04.2 **Outer planets** follow D-03.
- BR-04.3 **Rahu and Ketu.** They are always 180 degrees apart and cannot be combust (shown "-"). Mean nodes always move retrograde. True nodes are retrograde most of the time and briefly direct. The table shows retrograde or direct according to the chosen node type, and never shows a node as direct without that basis.
- BR-04.4 Combust is set only when the orb rule in M03 is met.
- BR-04.5 Eclipse flag is shown only when an eclipse applies to the displayed date; otherwise hidden.
- BR-04.6 Movement summaries describe status changes and dates only. Phrases such as "good time", "bad for", "will bring luck", "malefic effect" are forbidden (Appendix I).

**Data.** PlanetPosition (calc\_run\_id, planet, sidereal\_long, tropical\_long, speed, rashi\_index, degrees\_in\_rashi, nakshatra\_index, pada, is\_retrograde, is\_combust, is\_eclipse, dignity, sign\_relation).

**Edge cases.** Stationary planet: show "Stationary" for one day. Moon near a Nakshatra boundary: boundary indicator. Combust on a day when separation changes quickly (Mercury): status as of the instant.

**Acceptance.** AC-04.1 For the reference instant, Sun to Saturn longitudes match the reference within tolerance. AC-04.2 Pada matches the M06 formula. AC-04.3 Sign relation and Dignity are separate columns. AC-04.4 No predictive language.

### M05. Vimshottari Dasha Calculator

**Purpose.** Calculate and show the 120-year sequence from the birth Moon's Nakshatra: balance, Mahadasha dates, and Antardashas on demand.

**Rules.** Durations in years: Ketu 7, Venus 20, Sun 6, Moon 10, Mars 7, Rahu 18, Jupiter 16, Saturn 19, Mercury 17 (total 120). Fixed order: Ketu, Venus, Sun, Moon, Mars, Rahu, Jupiter, Saturn, Mercury. The first Mahadasha is the lord of the Moon's birth Nakshatra (Appendix A.2). Balance at birth = remaining fraction of the Moon's Nakshatra times that lord's duration. An Antardasha length = Mahadasha years times Antardasha lord's years divided by 120, in the same order starting with the Mahadasha lord.

**Reference design.** A "Vimshottari Dasha" panel with "Balance of Dasha: JUPITER 6 Y 1 M 20 D", a Mahadasha list (planet abbreviation and a d/m/yyyy date) and the note "tap any row to show Antar Dasha". The listed dates are Mahadasha **end** dates (D.2).

- FR-05.1 Input: birth Moon sidereal longitude (M03) and birth instant.
- FR-05.2 Compute the birth Mahadasha lord and balance (years, months, days) from integer arithmetic on the Moon's position.
- FR-05.3 Display the balance as "PLANET Y M D".
- FR-05.4 Mahadasha list shows **start and end** dates (d/m/yyyy), starting from the birth Mahadasha.
- FR-05.5 Tapping a Mahadasha expands its Antardashas with start and end dates.
- FR-05.6 Abbreviations with tooltips: Ke Ketu, Ve Venus, Su Sun, Mo Moon, Ma Mars, Ra Rahu, Ju Jupiter, Sa Saturn, Me Mercury.
- FR-05.7 Show the basis: Moon's Nakshatra, pada, ayanamsha, birth-time status, year-length rule.
- FR-05.8 Dates computed to the day.
- FR-05.9 Free users see the Mahadasha list. Antardasha and the full timeline are paid (M22) at launch; the paywall text is neutral.

**Business rules.** BR-05.1 Labels say "Jupiter Mahadasha (calculated period)", never "Jupiter period will bring". BR-05.2 Year length: calendar-year arithmetic by default (D-07); alternatives are configuration variants documented with their date differences. BR-05.3 State that the calculation uses the sidereal Moon and the chosen ayanamsha. BR-05.4 Results are stored per profile with an inputs hash.

**Data.** DashaRun (profile\_id, calc\_run\_id, birth\_moon\_nakshatra, balance\_planet, balance\_years, balance\_months, balance\_days), DashaPeriod (level MAHA or ANTAR, planet, start\_date, end\_date, parent\_id), DashaConfig (system, durations, order, year\_rule, version).

**Edge cases.** Unknown birth time follows BR-02.1. Moon exactly on a Nakshatra boundary: the instant belongs to the Nakshatra that starts there. Dates outside the supported range: clear message.

**Acceptance.** AC-05.1 TC-DASHA-01 reproduces the sample balance (plus or minus 1 day until the month-length rule is pinned) and all nine end dates. AC-05.2 Each Mahadasha expands to nine Antardashas summing to its duration. AC-05.3 All labels pass the copy review.

### M06. Raasi and Nakshatra Calculator

**Purpose.** Compute Janma Raasi, Janma Nakshatra and Pada from the birth Moon's sidereal longitude, and today's Moon Nakshatra for the daily view.

- FR-06.1 Janma Raasi index = (longitude in integer units divided by one sign) + 1 (1 Mesha to 12 Meena).
- FR-06.2 Janma Nakshatra index = (longitude divided by one Nakshatra) + 1 (1 Ashwini to 27 Revati).
- FR-06.3 Pada = ((longitude mod one Nakshatra) divided by one Pada) + 1. Integer division throughout.
- FR-06.4 Names at launch in **Sanskrit, Tamil and English** (Appendix A, with review status). Include reviewed Hindi, Telugu, Kannada and Malayalam names before launch.
- FR-06.5 Detail view shows Nakshatra lord, deity, symbol and Gana where approved.
- FR-06.6 Daily view: Moon Nakshatra at sunrise and at the current instant; if it changes during the day, show both with times.
- FR-06.7 Boundary indicator within 1 degree of a Nakshatra or Pada boundary.
- FR-06.8 Janma values are never replaced by today's Moon.

**Business rules.** BR-06.1 All boundaries use sidereal longitude with the configured ayanamsha. BR-06.2 Cards "Your Janma Raasi" and "Today's Moon Raasi" are separate; the daily prayer rule states which it uses. BR-06.3 Regional name variants link to the same canonical index.

**Worked example (from the sample).** Moon 28-13-08 Aquarius = 300 degrees + 28-13-08 = 1,181,588 arc-seconds. Raasi: 1,181,588 / 108,000 = 10.94, index 10, so Raasi 11 Kumbha. Nakshatra: 1,181,588 / 48,000 = 24.62, index 24, so Nakshatra 25 Purvabhadra. Remainder 1,181,588 - 24 x 48,000 = 29,588 arc-seconds; 29,588 / 12,000 = 2.47, so Pada 3. Result: Kumbha, Purvabhadra, Pada 3.

**Data.** Nakshatra (index, name\_i18n, lord, deity, symbol, gana, start\_long, end\_long), Raasi (index, name\_i18n, lord, element, modality).

**Acceptance.** AC-06.1 The worked example reproduces. AC-06.2 100 test longitudes including boundaries match the reference table. AC-06.3 Names show in the selected language and script.

### M07. Birth Chart and Divisional Charts (complete launch)

**Purpose.** D1 Rashi chart, researched divisional charts and specified regional layouts, validated before launch.

- FR-07.1 Compute Lagna and house cusps from M03 per D-05.
- FR-07.2 Place each planet in its sign and house.
- FR-07.3 Show C, R, exalted, debilitated, own marks.
- FR-07.4 North Indian renderer (diamond, 12 houses, Lagna marked).
- FR-07.5 South Indian renderer (fixed-sign square, Lagna marked, centre area for title).
- FR-07.6 No overlap for empty or crowded houses; on mobile offer a list view.
- FR-07.7 Chart data is renderer-independent; renderers are separate modules.
- FR-07.8 Each chart shows convention set, Lagna and birth-time status.
- FR-07.9 Image export (complete launch).
- FR-07.10 Unknown birth time: sign-based chart only, labelled "Birth time unknown".

**Business rules.** BR-07.1 Rendering conventions come from the research document. BR-07.2 Interpretive text is out of scope. BR-07.3 **D9 (Navamsa)** is a continuous cycle of 9 divisions of 3 degrees 20 minutes per sign: D9 sign index = floor(sidereal longitude / 3 degrees 20 minutes) mod 12, counting from Aries. Other vargas (D3, D7, D10, D30 and so on) each have their own rules and are implemented only after research.

**Acceptance.** AC-07.1 D1 for the reference profile matches the reference Kundli in each renderer. AC-07.2 Visual regression tests pass for empty and crowded houses. AC-07.3 Unknown birth time shows the sign-based version with the warning.

### M08. Prayer Recommendation Engine

**Purpose.** Recommend approved prayers for the day from approved rules only.

**Principles.** Recommendations come from an approved rule set, never from AI or inference. A rule links user attributes (Raasi, Nakshatra, weekday, Tithi, festival, deity preference, language, length) to approved prayer IDs. A recommended prayer must be APPROVED in the current content version. Parihara needs M17 gating. **Launch rule priority leads with weekday, deity and festival rules**; Nakshatra and Raasi collections ship only where an authoritative source for the rule exists (R7).

| Rule type | Example condition | Example output |
| --- | --- | --- |
| DAILY\_GENERAL | Always | Approved morning collection |
| WEEKDAY | Vara is Sunday | Approved Surya set |
| FESTIVAL | Festival is Pradosham | Approved Shiva set |
| NAKSHATRA\_COLLECTION | Janma Nakshatra is Rohini | Approved collection, if sourced |
| RAASI\_COLLECTION | Janma Raasi is Kumbha | Approved collection, if sourced |
| DEITY\_PREFERENCE | User selects Vishnu | Approved Vishnu prayers |
| LENGTH\_PREFERENCE | Under 2 minutes | Short texts |
| LANGUAGE | Display language Tamil | Approved Tamil translation |

- FR-08.1 Compute at the start of the user's local day (configurable) and when profile or preferences change.
- FR-08.2 Ranking: user deity and preferences, then festival, then weekday, then Nakshatra and Raasi collections, then general daily.
- FR-08.3 Each result returns prayer ID, content version, reason code, source reference and convention used.
- FR-08.4 "Why this prayer?" shows the rule name and the authority behind it.
- FR-08.5 User can skip, save or mark "Already recited"; the engine avoids repetition.
- FR-08.6 If no rule matches, fall back to the approved general collection for the user's language and length.
- FR-08.7 Admin can preview recommendations for a sample profile before publishing a rule set.
- FR-08.8 Rule changes are versioned; users keep the reason code of the version they received.

**Business rules.** BR-08.1 Each rule has source, tradition, reviewer, approved prayer IDs, conditions, exclusions, effective date, version. BR-08.2 No rule without reviewer sign-off can be activated. BR-08.3 Exclusions apply first. BR-08.4 If no approved translation exists, show the original and transliteration with a message, never machine translation. BR-08.5 Maximum 1 primary and 3 optional recommendations a day. BR-08.6 Reason text is neutral and claims no outcome.

**Data.** RecommendationRule (id, type, conditions\_json, approved\_prayer\_ids, source\_ids, tradition, reviewer\_id, status, version, effective\_from, effective\_to), RecommendationLog (user\_id, date, prayer\_id, content\_version, rule\_id, rule\_version, action\_taken).

**Edge cases.** Incomplete profile: general daily only, with a prompt. Unknown birth time: Nakshatra rules use the BR-02.1 result, and the user chooses whether to use them. Conflicting rules: FR-08.2 order resolves; log the conflict. Festival spanning two days: use the M19 date rule.

**Acceptance.** AC-08.1 Every recommendation traces to an APPROVED prayer and rule. AC-08.2 Results for a fixed profile and date are reproducible. AC-08.3 "Why this prayer?" shows rule and source.

### M09. Prayer Library and Canonical Text

**Purpose.** Store and display prayers as canonical records with full metadata.

**Content types** (each distinct, never merged under "mantra"): Mantra; Stotra; Stuti; Ashtakam; Kavacham; Namavali; Ashtottara Shatanamavali; Sahasranama; Dhyana Shloka; Sukta; Mangalashtakam; Suprabhatam; Bhajan (if in scope); Prabandham selection; Shanti mantra; Invocation; Closing prayer; Parihara text (gated by M17).

| Field | Required | Notes |
| --- | --- | --- |
| prayer\_id | Yes | Stable, never reused |
| canonical\_title\_sa | Yes | Devanagari |
| alternate\_titles | No | Per language |
| content\_type | Yes | From the list above |
| deity\_ids | No | Multiple allowed |
| tradition\_id | Yes | Smarta, Srivaishnava, Shaiva, Shakta, Ganapatya, Saura, Vedic and others |
| sampradaya\_id | No | Lineage |
| canonical\_text\_sa | Yes | Exact text, read-only after approval |
| source\_id, location\_in\_source | Yes | Edition, chapter, verse, page |
| recension | Conditional | Required for Vedic texts |
| transliteration\_scheme | Yes | For example IAST |
| audio\_id | No | M13 |
| restrictions | Yes | None, or initiation required |
| reviewer\_ids, status, content\_version | Yes | M11 |
| length\_category | Yes | Short, medium, long (from syllables) |
| ritual\_context | No | From the tradition |
| rights\_status | Yes | M10 |

- FR-09.1 Public library lists APPROVED prayers only.
- FR-09.2 Detail page: Devanagari text, transliteration, approved translation, source citation, tradition, deity, ritual context, length, reviewer attribution.
- FR-09.3 "Original text is unchanged" notice on translations.
- FR-09.4 Filters: deity, type, category, language, length, tradition.
- FR-09.5 Bookmark and share link (title only in preview); print view at the complete launch.
- FR-09.6 Font-size control; verse line breaks preserved.
- FR-09.7 Correct Devanagari shaping and fonts; verses numbered where the source numbers them.
- FR-09.8 Stable URLs.
- FR-09.9 Restricted content shows a neutral notice and is hidden from users without the entitlement (policy D-16).

**Business rules.** BR-09.1 Canonical text is immutable after approval; corrections create a new version through review. BR-09.2 Restricted-content visibility follows the tradition, confirmed by the reviewer. BR-09.3 No user-generated prayers. BR-09.4 Publish only where the source edition permits reproduction; if only the translation lacks rights, withhold it.

**Acceptance.** AC-09.1 Every published prayer shows citation and reviewer. AC-09.2 Canonical text equals the approved version byte for byte. AC-09.3 Search and filter results match the test set.

### M10. Source and Provenance Management

**Purpose.** Record every source and its permissions.

**Source record.** source\_id, title (original and transliterated), tradition, recension, author or compiler, edition, publisher, year, ISBN or catalogue reference, page and verse convention, language and script, digital provenance, reliability notes, edition comparison notes, rights status (public domain, licensed, permission granted, not permitted), rights holder, permitted uses, permission expiry, internal file reference, date verified, verifier.

- FR-10.1 A source must exist before any prayer uses it.
- FR-10.2 Source edits create an audit entry.
- FR-10.3 Publishing is blocked for "not permitted".
- FR-10.4 Scans and PDFs are never public; only rendered canonical text where permitted.
- FR-10.5 Source list shows dependent prayers; changing a source flags them for review.
- FR-10.6 Attribution text is generated from the source record.

**Business rules.** BR-10.1 Ancient does not mean free: modern editions, translations, recordings and typesetting may carry rights. BR-10.2 Reliability is a documented assessment, not a claim of authority. BR-10.3 The platform never invents citations; missing fields block publication.

**Acceptance.** AC-10.1 Publishing with a missing source field fails with a clear error. AC-10.2 "Not permitted" blocks linked prayers.

### M11. Review and Approval Workflow

**States.** DRAFT, SUBMITTED, IN\_REVIEW, NEEDS\_CHANGES, APPROVED, PUBLISHED, then SUPERSEDED or ARCHIVED. REJECTED is terminal for a version.

**Roles.** Researcher (drafts, sources); qualified text reviewer; second reviewer (required for Vedic texts and where the tradition requires); language reviewer (transliteration, translations); tradition advisor (rules, parihara); authorised editor (publishes); admin (roles, settings).

- FR-11.1 Each transition records actor, timestamp, comment, version.
- FR-11.2 Reviewers see entered text beside the source reference with a checklist: text match, accents and sandhi, source reference, translation accuracy, rights, restriction.
- FR-11.3 Vedic texts need two reviewers; the second cannot be the first reviewer or the researcher.
- FR-11.4 Publish requires source linked, rights permitted, reviewers approved, translation statuses approved.
- FR-11.5 Corrections to a published prayer create a new DRAFT version with a reason code.
- FR-11.6 The creator cannot publish.
- FR-11.7 Reviewer dashboard: pending, overdue, workload.
- FR-11.8 Rejection requires a reason.
- FR-11.9 **Text integrity.** Canonical text is entered twice independently or compared against two independent digital editions; any mismatch blocks submission until a reviewer resolves it against the source.

**Business rules.** BR-11.1 AI may assist only with duplicate detection and draft metadata; it cannot change canonical text, be marked as a reviewer, or publish. BR-11.2 Published content is locked and versioned. BR-11.3 Reviewer qualifications are recorded and limit assignment.

**Acceptance.** AC-11.1 No prayer reaches PUBLISHED without all approvals. AC-11.2 The audit log shows every transition. AC-11.3 A researcher cannot approve their own submission (tested).

### M12. Language, Transliteration and Translation

**Launch languages.** Interface and reviewed translations: English, Tamil, Hindi, Telugu, Kannada and Malayalam. Canonical text: Sanskrit in Devanagari. Transliteration: IAST (default Latin) and Tamil script where approved (D-09). Each supported language requires reviewed resources before launch.

- FR-12.1 User chooses interface language, prayer language, transliteration scheme and whether to show the translation.
- FR-12.2 Original Sanskrit stays visible with a translation unless the user picks "translation only" (default: keep original).
- FR-12.3 Translation records are separate, with their own version, reviewer and status.
- FR-12.4 Search accepts Latin transliteration, Devanagari, Tamil script and English titles; diacritic handling configurable.
- FR-12.5 NFC normalisation for all stored text.
- FR-12.6 Devanagari and Tamil fonts bundled; line-wrap tested on Android and iOS.
- FR-12.7 Interface strings in reviewed translation files.
- FR-12.8 Dates and numbers follow the language; Indian numbering optional.
- FR-12.9 Regional names use the approved name table.

**Business rules.** BR-12.1 A translation never replaces canonical text (R5). BR-12.2 With no approved translation, show the original and a message. BR-12.3 Machine translation may draft interface strings only with language-reviewer sign-off, and is never used for prayers. BR-12.4 If canonical text changes, translations become "needs review".

**Acceptance.** AC-12.1 Switching language does not change Sanskrit text. AC-12.2 Devanagari, IAST and Tamil-script test queries return the expected prayer. AC-12.3 Fonts render without boxes or broken conjuncts on test devices.

### M13. Audio Recitation (complete launch)

- FR-13.1 Audio links to a specific prayer content version; if the text changes, the audio is flagged.
- FR-13.2 Controls: play, pause, speed (0.75x, 1x, 1.25x), repeat, background play on mobile.
- FR-13.3 Offline download only where rights allow.
- FR-13.4 Recording record: performer, date, studio or source, licence, permitted uses, expiry, rights holder.
- FR-13.5 Text follow-along needs human-reviewed timestamp alignment.

**Rules.** BR-13.1 No audio without a rights record. BR-13.2 Recitation style (Vedic, regional) is labelled. **Acceptance.** AC-13.1 Audio without a rights record cannot be linked. AC-13.2 Playback works on the latest two versions of major browsers and mobile OS.

### M14. Home Dashboard and Daily Experience

**Cards, in order.** (1) Greeting and date, Gregorian and Panchang, for example "Saturday, \[date\], \[Tamil month\], \[Paksha\]", with the Panchang part from M18 and verified against the reference Panchangam (28 Nov 2026 falls in Karthigai, not Margazhi). (2) Today's recommended prayer (M08). (3) Panchang summary (M18). (4) Your Raasi and Nakshatra (M06). (5) Planetary movement summary (M04). (6) Continue reading (M16). (7) Festival or vrata notice (M19). (8) Reminder status (M15).

- FR-14.1 Loads within 2 seconds on 4G using cached daily data.
- FR-14.2 Card reordering (complete launch).
- FR-14.3 Empty states: incomplete profile prompts birth details; no recommendation shows the general collection.
- FR-14.4 Recalculated at local midnight or the configured daily start.
- FR-14.5 Shows the calculation timestamp for planetary data.

All eight dashboard cards ship at the complete launch. **Acceptance.** AC-14.1 All cards render for a complete and an empty profile. AC-14.2 No predictive text.

### M15. Reminders and Notifications

**Channels.** Push (mobile and web), email, optional consent-based SMS, in-app banner.

- FR-15.1 One or more daily reminders with time and days.
- FR-15.2 Text in the user's language.
- FR-15.3 Notifications show the prayer title only, not the text.
- FR-15.4 Snooze 10 and 30 minutes.
- FR-15.5 Quiet hours.
- FR-15.6 Festival reminders are opt-in per festival (M19).
- FR-15.7 Ask for notification permission after the first prayer read, with an explanation.
- FR-15.8 Unsubscribe links on all emails; marketing needs separate consent.

**Rules.** BR-15.1 No predictions or fear-based content. BR-15.2 Respect device time zone and DST. **Acceptance.** AC-15.1 Reminder fires within 60 seconds in 99% of cases. AC-15.2 Opt-out stops that reminder type immediately.

### M16. Bookmarks, Reading Progress and Favourites

- FR-16.1 Bookmarks and user-named collections.
- FR-16.2 Reading progress for long texts saved per verse or section.
- FR-16.3 "Continue reading" card.
- FR-16.4 Optional practice-day count, can be turned off, no penalty for missed days.
- FR-16.5 Sync across devices for logged-in users.
- FR-16.6 Export as a list (complete launch).

**Rules.** BR-16.1 A bookmark opens the latest approved version; the reader sees a notice if the text changed. **Acceptance.** AC-16.1 Sync within 10 seconds across two devices. AC-16.2 A deleted prayer shows an archived notice, not a crash.

### M17. Parihara (Remedial Worship) Module (complete launch)

**Critical rule.** An authentic prayer is not automatically a parihara. A parihara must be recommended by an identified authority, not inferred from Raasi or Nakshatra. Users are never told a planet is harmful to them or that a remedy guarantees an outcome.

**Gating checklist (all seven answered and approved before publishing).** (1) Which authority or lineage recommends it? (2) Which primary source or commentary supports it? (3) General devotional use or a qualified practitioner? (4) Any initiation, preparation or restriction? (5) Is the text verified independently of the claimed effect? (6) What wording can be shown without prediction or promise? (7) Does it comply with the no-predictions policy?

- FR-17.1 Items carry a `parihara_gate` status.
- FR-17.2 Display: "Traditional practice recommended by \[authority\]. Shown for devotional and educational purposes. This app does not predict outcomes."
- FR-17.3 No purchase prompts for ritual items.
- FR-17.4 Medical, financial or legal questions in any free-text input are redirected to professionals.
- FR-17.5 Graha Shanti, Navagraha worship, japa counts, homa and dana appear as descriptive text with a source link and a note to consult a qualified practitioner.
- FR-17.6 Japa counts and procedures only when the source gives them.
- FR-17.7 Users can hide parihara content.

**Rules.** BR-17.1 Parihara is never triggered by a dosha label (for example "Manglik"). BR-17.2 No medical or health claims. BR-17.3 No payment prompts linked to a parihara; donations, if ever added, are a separate feature (D-17). **Acceptance.** AC-17.1 An item without all gating answers cannot be published. AC-17.2 Screens pass copy review.

### M18. Panchang and Muhurta Display

**Daily elements.** Vara; Tithi (name, Paksha, start and end); Nakshatra (name, pada where relevant, start and end); Panchang Yoga; Karana; sunrise, sunset, moonrise, moonset; lunar month (Amanta or Purnimanta per convention), Samvatsara, Ayana, Ritu where the calendar uses them.

**Muhurta windows (display only).** Rahu Kalam, Yamagandam, Gulika Kalam, Abhijit, Dur Muhurta, Brahma Muhurta; Choghadiya, planetary hours and Amrit Kalam only if the convention uses them.

- FR-18.1 Drik (Thirukanitha) Tamil Panchangam is the baseline (D-10). Telugu, Kannada, Malayalam, North Indian, Bengali and Sinhala conventions require research, specification and validation before the complete launch. Each convention sets month system, day boundary rule, Muhurta list and naming.
- FR-18.2 Each element shows start and end times, with a label when it spans midnight.
- FR-18.3 Muhurta windows are computed from sunrise and sunset or clock-time rules per convention; the method label is shown.
- FR-18.4 Show the rule source and the reference Panchangam used for validation.
- FR-18.5 Festival dates follow M19.
- FR-18.6 A convention note explains that regional Panchangams can differ, including Vakya versus Drik.

**Rules.** BR-18.1 Show all Tithi and Nakshatra transitions in the day, not only the value at sunrise. BR-18.2 Windows are never called "auspicious" or "inauspicious" as fact; use "Traditionally considered" with a source. BR-18.3 No outcome claims.

**Data.** PanchangDay (date, place\_id, convention\_id, vara, tithi\_segments, nakshatra\_segments, yoga\_segments, karana\_segments, sunrise, sunset, moonrise, moonset, muhurta\_windows), ConventionRule.

**Acceptance.** AC-18.1 For reference dates all five elements match the chosen reference Panchangam within 1 minute. AC-18.2 Rahu Kalam for a test place matches within 1 minute. AC-18.3 Each element carries a convention label.

### M19. Festival and Vrata Calendar (complete launch)

- FR-19.1 Festival list per convention.
- FR-19.2 Record: names, date rule (Tithi and Nakshatra condition), regional variation, approved associated prayers, sourced observance notes.
- FR-19.3 Dates computed from the Panchang engine; admin verifies a full year against the reference Panchangam before publishing.
- FR-19.4 Reminders opt-in.
- FR-19.5 Users can add family festival reminders.
- FR-19.6 Date changes after a reference calendar change are flagged to admins.

**Rules.** BR-19.1 Display the convention and region with every date. BR-19.2 Observance rules come only from the chosen traditional authority. BR-19.3 Fasting rules are traditional information only; no dietary, medical or fasting-safety advice. **Acceptance.** AC-19.1 Test-year dates match the reference calendar within the convention. AC-19.2 Reminders switch on and off individually.

### M20. Search

- FR-20.1 Global search box.
- FR-20.2 Across prayers (titles, alternate titles, first line), deities, Nakshatras, Raasis, festivals.
- FR-20.3 Input in English, Devanagari, Tamil script, IAST and simplified Latin.
- FR-20.4 Diacritic-insensitive matching (configurable) and typo tolerance (edit distance 1 to 2).
- FR-20.5 Results grouped by type, sorted by relevance, filterable.
- FR-20.6 Query logs contain no personal identifiers.
- FR-20.7 "No results" suggests categories and offers a request form (M27).

**Acceptance.** AC-20.1 Top 5 results for 30 known queries include the expected prayer. AC-20.2 p95 under 500 ms at complete launch library size.

### M21. Subscriptions and Payments (complete launch)

**Start gates.** (a) Platform billing rules re-checked, (b) gateway chosen, (c) 50 rights-cleared prayers published, (d) legal review of terms done.

**Platform billing position.** On the web, a gateway with UPI, cards and net banking applies. Inside native apps, digital subscriptions generally must use the platform's billing: Google Play requires Play Billing by default but permits an alternative billing programme for India, and Play supports UPI Autopay **\[VERIFIED\]**; Apple's India treatment of UPI and recurring payments **\[VERIFY\]**. The Supreme Court is hearing a challenge to Play billing terms (November 2026), so re-check at the gate. Platform billing validation is a required launch gate for both mobile apps.

**Methods.** UPI (QR, UPI ID, intent), UPI AutoPay or e-mandate, cards with tokenisation, net banking, optional wallets; international cards at the complete launch.

**Gateway selection \[D-11\].** Criteria: UPI and AutoPay support, pricing, settlement time, dispute handling, webhook reliability, PCI-DSS scope, documentation, Indian-entity support, fit with RBI payment aggregator and recurring-payment rules **\[VERIFY\]**. Legal review required.

**Plans.** Free tier: general daily prayer, basic Raasi and Nakshatra, planetary positions, Mahadasha list. Premium monthly and annual: Antardasha and full timeline, full library, extended reminders, festival packs, no ads. Lifetime bundle and prices are D-12, after competitor research.

- FR-21.1 Checkout shows plan, price (GST-inclusive), period, renewal terms, cancellation method, refund policy.
- FR-21.2 Payment status is confirmed by webhook, not only the redirect.
- FR-21.3 Idempotency key per payment request.
- FR-21.4 Order states: CREATED, PENDING, then SUCCESS, FAILED, CANCELLED or REFUNDED.
- FR-21.5 GST-compliant invoice with an invoice number sequence **\[VERIFY\]** with an accountant.
- FR-21.6 Renewal: reminder and pre-debit notice as regulation and the gateway require, automatic debit where the mandate is active, retry schedule, grace period, then downgrade.
- FR-21.7 Cancel from settings; access continues to period end.
- FR-21.8 Refunds handled in admin with reason and approval.
- FR-21.9 Plain failure message suggesting alternatives.
- FR-21.10 No card numbers stored; gateway tokens only.
- FR-21.11 INR for Indian users; other currencies at the complete launch.
- FR-21.12 Coupons (complete launch).

**Rules.** BR-21.1 Entitlements are granted only on webhook-confirmed success. BR-21.2 Refund and cancellation terms are visible before purchase. BR-21.3 No payment prompt inside parihara content. BR-21.4 Donations are a separate flow with separate receipts. BR-21.5 Payment records retained as tax law requires (confirm period with an accountant).

**Edge cases.** Paid but shows failure: reconcile pending orders every 5 minutes. Duplicate webhook: idempotent by gateway payment ID. Mandate rejected: notify with a re-authorisation link. Refund after use: per policy. Currency mismatch: reject.

**Data.** Plan, Subscription, Order, Payment, Refund, Invoice, Coupon (Appendix C).

**Acceptance.** AC-21.1 Sandbox UPI payment grants entitlement within 10 seconds. AC-21.2 A duplicate webhook creates no second entitlement. AC-21.3 Cancel stops renewal and keeps access to period end. AC-21.4 No full card number appears in logs or database (security scan).

### M22. Entitlements (complete launch)

| Feature | Free | Premium |
| --- | --- | --- |
| Daily recommended prayer | Yes | Yes |
| Full prayer library | Limited (for example 20 prayers) | Full |
| Raasi and Nakshatra | Yes | Yes |
| Planetary positions (current and birth) | Yes | Yes |
| Mahadasha list | Yes | Yes |
| Antardasha and full timeline | No | Yes |
| Panchang daily | Basic | Full with all Muhurta windows |
| Reminders | 1 | Unlimited |
| Festival calendar | Major festivals | Full |
| Family profiles | 1 | Up to 5 |
| Bookmarks | 20 | Unlimited |
| Audio (when available) | No | Yes |

- FR-22.1 Entitlements are checked in the backend for every paid feature.
- FR-22.2 Grace period after expiry: 3 days (D-13).
- FR-22.3 Upgrade prompts are neutral and list what is included.
- FR-22.4 Changes apply within 60 seconds of the webhook.
- FR-22.5 A free user tapping a locked Antardasha sees the Mahadasha list and a neutral upgrade message.

**Acceptance.** AC-22.1 Downgrade removes premium features at period end. AC-22.2 Direct API calls to premium endpoints from free accounts return 403.

### M23. Admin Dashboard

| Admin module | Function |
| --- | --- |
| Dashboard | Pending reviews, failed payments, active subscriptions, daily users, calculation errors |
| Prayer, source, review workflow | Drafts, sources and rights, queue and approvals |
| Language management | Translations, transliterations, interface strings, reviewers |
| Recommendation rules | Create, approve, preview, version history |
| Planetary, Dasha, Panchang, chart settings | Ayanamsha, house system, orbs, node type, durations, conventions, verification runs |
| User management | Search, privacy-limited profile view, tickets, lock or unlock |
| Subscription management | Plans, orders, refunds, coupons (complete launch) |
| Notifications | Templates, opt-in campaigns, delivery logs |
| Audit logs, feature flags, reports | M24; rollout by tradition, region, group; coverage, turnaround, reconciliation |
| Roles and permissions | Researcher, Reviewer, Editor, Support, Finance, Admin |

- FR-23.1 Field-level RBAC (finance cannot edit prayers; support cannot see full birth data without a recorded reason).
- FR-23.2 Admin accounts require 2FA.
- FR-23.3 CSV import of prayer metadata only; canonical text is never bulk imported.
- FR-23.4 Preview of any prayer in all supported languages before publishing.
- FR-23.5 Calculation preview: enter a test profile and view Raasi, Nakshatra, Dasha and the planetary table.
- FR-23.6 Payment reconciliation view against settlement reports.
- FR-23.7 Export of audit logs and content inventory.
- FR-23.8 Admins cannot see passwords.
- FR-23.9 Support impersonation, if allowed (D-18), is view-only, logged and time-limited.

**Acceptance.** AC-23.1 Each module is reachable only by roles with permission (tested). AC-23.2 Every admin write is logged in M24.

### M24. Audit Logs

- FR-24.1 Log who, what, when, IP, and before and after values for content, rules, settings, payments, users and roles.
- FR-24.2 Append-only and tamper-evident (hash chain or write-once storage).
- FR-24.3 Search by actor, object, date range, action.
- FR-24.4 Retention per policy, access limited to the audit role.
- FR-24.5 Export for compliance review.

**Acceptance.** AC-24.1 A content approval appears with reviewer ID and version. AC-24.2 Attempted deletion of a log entry is blocked and logged.

### M25. Privacy, Consent and Data Rights

**Legal context \[VERIFIED 29 Nov 2026\].** The DPDP Act 2023 and the DPDP Rules 2025 (notified 13 Nov 2025) apply. Core obligations (notice, consent, security safeguards, breach notification, erasure, children's data: Rules 3, 5 to 16, 22, 23) commence about 13 May 2027. Consent Manager rules commence after 12 months (13 Nov 2026). Rules 1, 2 and 17 to 21 are already in force. Processing a child's data (under 18) needs verifiable parental consent under Rule 10, with narrow exemptions. Breach reporting has a 72-hour deadline. Counsel confirms the gazette text and any later amendments. If users in the EU or UK are targeted, GDPR or UK GDPR also applies **\[RESEARCH\]**.

**Personal data in scope.** Name, email, mobile, hashed password, birth date, time and place, derived results, preferences, bookmarks, reminders, payment references, device identifiers, logs.

- FR-25.1 Consent screen: Terms, Privacy Policy, purpose of birth-data use, optional marketing.
- FR-25.2 Birth data is used only for requested calculations and recommendations; never sold or shared for marketing.
- FR-25.3 Users can view, download (machine-readable) and delete their data.
- FR-25.4 Marketing consent can be withdrawn at any time.
- FR-25.5 Grievance officer contact on the Privacy page.
- FR-25.6 Retention schedule (Appendix E) runs as automated jobs.
- FR-25.7 Breach response procedure documented and tested, meeting the 72-hour deadline.
- FR-25.8 **Age.** Default: users under 18 can register only with verifiable parental consent (D-14). Until the consent flow is built, complete launch restricts sign-up to 18 and over with an age declaration.
- FR-25.9 Analytics anonymised or pseudonymised with opt-out.
- FR-25.10 Cookie banner with categories.

**Acceptance.** AC-25.1 A data export is produced within the legally required period and tested. AC-25.2 Deleted account data is absent from the primary database and from backups after the rotation window.

### M26. Security

- FR-26.1 HTTPS everywhere, HSTS.
- FR-26.2 Argon2id or bcrypt with suitable cost.
- FR-26.3 Encryption at rest and in transit.
- FR-26.4 Secrets in a secrets manager.
- FR-26.5 RBAC, least privilege.
- FR-26.6 Rate limiting on login, OTP, reset, search, payments.
- FR-26.7 Input validation, output encoding, protection from SQL injection, XSS, CSRF.
- FR-26.8 Dependency scanning and a patch schedule.
- FR-26.9 Penetration test before launch and yearly.
- FR-26.10 Payment data handled by the gateway (PCI-DSS SAQ-A or equivalent).
- FR-26.11 Encrypted backups; restore tested quarterly.
- FR-26.12 Incident response plan with user and regulator notification within legal time.
- FR-26.13 Security headers (CSP, X-Frame-Options, Referrer-Policy).
- FR-26.14 Bot protection on sign-up and reset.

**Acceptance.** AC-26.1 No critical or high open pentest findings at launch. AC-26.2 Restore completes within the RTO.

### M27. Support and Help Desk (complete launch)

- FR-27.1 In-app help and FAQ, multi-language.
- FR-27.2 Contact form: category (account, payment, content, technical, content suggestion), description, optional attachments.
- FR-27.3 Ticket tracking with status and reference number.
- FR-27.4 Content suggestions go to the review queue, never directly to the library.
- FR-27.5 Support agents cannot view or change canonical text.
- FR-27.6 Response-time target (for example 2 working days) shown.

**Acceptance.** AC-27.1 A ticket from the app appears in the admin queue with language and category.

### M28. Settings and Preferences

- FR-28.1 Interface language. FR-28.2 Prayer language and transliteration scheme. FR-28.3 Calendar convention and month system. FR-28.4 Ayanamsha and house system (advanced). FR-28.5 Planetary display: sidereal or tropical, outer planets on or off. FR-28.6 Prayer preferences: deity, length, categories, weekday rules, Nakshatra-based collections. FR-28.7 Notification preferences. FR-28.8 Accessibility: font size, high contrast, reduced motion. FR-28.9 Privacy settings. FR-28.10 Account settings. FR-28.11 Subscription settings (complete launch).

**Rule.** BR-28.1 Advanced astrology settings warn that changing them changes results.

### M29. Analytics and Monitoring

- FR-29.1 Product analytics (anonymised): daily users, reads, bookmarks, reminder opt-in, funnel, retention.
- FR-29.2 Content analytics: most-read prayers, searches with no results, coverage by deity and language.
- FR-29.3 Calculation monitoring: error rate, latency, failed runs, nightly drift against the reference test set.
- FR-29.4 Application monitoring: uptime, latency, errors, alerts.
- FR-29.5 Payment monitoring (complete launch): success rate by method, webhook lag, reconciliation mismatches.
- FR-29.6 Dashboards for product, engineering, content and finance.

**Acceptance.** AC-29.1 Alert within 5 minutes of the error rate crossing its threshold. AC-29.2 A nightly reference failure is reported to the tradition advisor and engineering.

### M30. Testing and Validation

**Test types.** Unit tests for formulas (Raasi, Nakshatra, Pada, Dasha, Panchang boundaries); reference tests (Appendix D); regression tests on ephemeris or convention change; content tests (source, reviewer, rights, text hash equals approved hash); copy-review scans for predictive and fear-based phrases; integration tests (email, SMS, push, and payments in sandbox before launch); end-to-end flows (sign-up, reset, profile, dashboard, read, bookmark, reminder, and checkout and cancellation before launch); usability tests including Tamil speakers; accessibility (WCAG 2.1 AA); performance; security; localisation.

**Validation protocol.** (1) Calculation validation against a trusted Panchangam and ephemeris. (2) Human validation of Dasha and chart outputs by a qualified astrologer, documented. (3) Content validation by qualified reviewers. (4) Release sign-off by the tradition advisor for calculation and content changes.

**Acceptance.** AC-30.1 All reference tests pass before release or documented exceptions are approved. AC-30.2 Test evidence is stored with the release record.

### M31. Infrastructure, DevOps and Release

- FR-31.1 Environments: development, staging (sandbox payments), production.
- FR-31.2 CI/CD with automated tests and security scans.
- FR-31.3 Feature flags.
- FR-31.4 Blue-green or canary backend releases.
- FR-31.5 Versioned, reversible migrations.
- FR-31.6 Content and rules deploy as versioned data.
- FR-31.7 Daily full and hourly incremental backups; restore tested quarterly.
- FR-31.8 Monitoring and on-call rota.
- FR-31.9 Coordinate complete Android/iOS store releases with the website launch after store approval and readiness checks.
- FR-31.10 Disaster recovery targets, for example RTO 4 hours and RPO 1 hour (to confirm).

### M32. Accessibility, Responsiveness and Localisation

- FR-32.1 Responsive from 360 px wide up. FR-32.2 WCAG 2.1 AA contrast, focus states, keyboard navigation. FR-32.3 Screen-reader labels for tables (M04) and text alternatives for charts (M07). FR-32.4 Dynamic text size. FR-32.5 Right-to-left not required at launch. FR-32.6 Bundled Devanagari and Tamil fonts with tested fallbacks. FR-32.7 Dates, numerals and times by language and convention. FR-32.8 Colour is never the only signal for retrograde or combust.

### M33. Non-Functional Requirements

| Category | Requirement |
| --- | --- |
| Performance | Dashboard under 2 s on 4G (p75). API p95 under 500 ms for cached results. Fresh calculation under 2 s. |
| Availability | 99.5% monthly uptime target. |
| Scalability | 100,000 registered and 10,000 daily users in year one (planning figures). |
| Accuracy | Longitude within Appendix D tolerance. Panchang boundaries within 1 minute of reference. |
| Reproducibility | Every result reproducible from stored inputs and configuration version. |
| Security, privacy, auditability | M26, M25, M24. |
| Data residency | Primary data in India if policy or counsel requires (D-15). |
| Localisation | Launch languages per M12. |
| Browsers | Latest two versions of Chrome, Edge, Safari, Firefox. |
| Mobile | Android 9 and above; iOS 15 and above, at the coordinated launch; engineering must validate compatibility with the selected SDK before pinning minimum OS versions. |
| Offline | Cached prayer text for paid users where rights allow (D-20). |

### M34. Notifications and Email/SMS Templates

**Minimum set.** Welcome; email verification; password reset; password changed; account locked; new-device login; payment successful with invoice; payment failed; renewal reminder; subscription cancelled; refund processed; account deletion requested and completed; support ticket created and updated; festival reminder (opt-in); daily prayer reminder.

- FR-34.1 Reviewed templates in English, Tamil, Hindi, Telugu, Kannada and Malayalam at launch.
- FR-34.2 No predictive or fear-based wording.
- FR-34.3 Security templates never show the reset token in a message preview.
- FR-34.4 Each template has a version and an owner.

### M35. Legal and Compliance Pages

Terms of Service (subscription terms, cancellation, refunds); Privacy Policy (birth-data purpose, retention, rights, grievance officer); Refund and Cancellation Policy; Disclaimer; Content Sources and Attribution; Cookie Policy; Accessibility Statement; Contact and grievance details.

**Disclaimer text.** "This app provides traditional devotional content and calculated astronomical information for spiritual and educational purposes. It does not provide predictions, medical advice or financial advice."

**\[RESEARCH\]** Legal counsel reviews all pages before launch.

## 7. Supplemental implementation requirements and module acceptance matrix

Each SUP entry is a proposed clarification of its corresponding module. It adds a testable implementation contract without silently changing the source. The acceptance column is additional to inherited AC entries.

| ID / module | Supplemental requirement | Additional acceptance scenario |
| --- | --- | --- |
| SUP-01 Account | Token consumption and password update shall be atomic; reused refresh tokens shall revoke the affected token family. Sensitive account operations shall require recent authentication. | Two simultaneous reset submissions produce one successful reset; replayed refresh token cannot mint another session. |
| SUP-02 Profile | Store local entered time, resolved UTC, applied offset, time-zone database version and override reason. Approximate windows shall have explicit start/end instants. | A DST overlap requires a resolved offset; invalid local times are not silently shifted. |
| SUP-03 Engine | A failed calculation shall return an explicit unavailable/error state; convention changes shall not mutate historical runs. | The same pinned input and engine/configuration versions reproduce the same numerical result. |
| SUP-04 Positions | Tropical and sidereal displays shall be clearly distinguished; Vedic labels shall state their sidereal basis even when tropical coordinates are shown. | Toggle display mode and verify Nakshatra is not recomputed from tropical coordinates. |
| SUP-05 Dasha | Intervals shall have an unambiguous boundary convention and explicit date-arithmetic version. Unknown-time ranges shall not be collapsed into an exact timeline. | Adjacent periods have no gaps or overlaps; first birth-period remainder is identified separately from a complete Mahadasha. |
| SUP-06 Raasi | Certainty shall be independent for Raasi, Nakshatra and Pada. | A range with one Raasi but two Nakshatras displays certain Raasi and candidate Nakshatras. |
| SUP-07 Charts | Renderers shall consume a shared calculation model rather than recalculate coordinates. | North/South Indian renderers contain identical planets/signs for the same run; unknown-time ambiguity remains visible. |
| SUP-08 Recommendations | Exclusions and visibility/rights gates shall run before ranking. Same-priority ties shall use a stable configured ordering. | Repeated evaluation of a fixed snapshot returns the same order; a withdrawn item is excluded even from a historical recommendation link. |
| SUP-09 Library | Only published, approved, rights-permitted and accessible versions shall be publicly retrievable. Approval alone shall not expose an unpublished draft. | Direct version URL, search and share preview all reject unpublished/restricted content. |
| SUP-10 Provenance | Rights expiration or prohibition shall suppress dependent content and trigger review; private source objects shall require authorization. | Expire a permission and verify detail, recommendations and search stop exposing the affected text. |
| SUP-11 Review | All state transitions shall validate the actor's role, qualifications, version and required prior approvals in one transaction. | Stale approval of an older draft cannot publish the newest version. |
| SUP-12 Languages | Normalize text before reviewer approval and hashing; no normalization or typography rewrite after approval may silently change the approved payload. | Language switch leaves the canonical text hash unchanged. |
| SUP-13 Audio | Playback and downloads shall enforce rights and entitlements independently of visible controls. | A copied media URL cannot bypass expired rights; changed text flags linked audio for review. |
| SUP-14 Home | Each card shall have loading, empty, error and unavailable behavior; missing data shall not be fabricated. | A failed planetary request does not prevent reading the daily prayer. |
| SUP-15 Reminders | Jobs shall carry reminder version, intended local occurrence and an idempotency key; consent and active status shall be rechecked at dispatch. | Duplicate job execution sends at most one provider request per occurrence; cancelled reminder is suppressed. |
| SUP-16 Reading | Progress shall identify prayer version and verse/section; migration to a new version shall be explicit when anchors change. | Changed verse numbering never jumps silently to an unrelated verse. |
| SUP-17 Parihara | All seven gate answers, advisor approval and neutral display copy shall be versioned together. | Missing one answer blocks publication through both UI and API. |
| SUP-18 Panchang | Cache keys shall include place/coordinates, local date, convention, sunrise standard and engine/reference versions. | Different locations or conventions cannot share an incorrect daily result. |
| SUP-19 Festivals | Only verified occurrences shall activate public festival recommendations and reminders. | A revised date cancels obsolete scheduled reminders and schedules the approved occurrence. |
| SUP-20 Search | Visibility, rights and entitlement filtering shall apply to snippets and suggestions as well as full results. | Restricted text is absent from autocomplete, snippets and stale index entries. |
| SUP-21 Payments | Signed webhook verification shall bind merchant, order, amount and currency; store provider event IDs and reconcile out-of-order events. | Incorrect amount/currency or forged signature never activates access. |
| SUP-22 Entitlements | Store effective start/end, source payment/subscription and policy version; derive checks centrally. | Cached permission expires or is invalidated within the approved access-change limit. |
| SUP-23 Admin | Require optimistic concurrency/version checks for content and configuration edits. | A stale editor cannot overwrite a newer approved update. |
| SUP-24 Audit | Sensitive changes shall fail safely if durable audit recording cannot be guaranteed; secret tokens and raw credentials shall never enter audit payloads. | Role grant without durable audit cannot complete. |
| SUP-25 Privacy | Export and deletion jobs shall be authenticated, tracked and scoped to the requesting user; downloaded exports shall expire. | Export includes owned profile/activity data and excludes another user's records and authentication secrets. |
| SUP-26 Security | Object ownership checks shall cover all profile, bookmark, reminder, invoice, export and ticket IDs. | An authenticated attacker substituting another user's ID receives no data. |
| SUP-27 Support | Attachments shall have type/size restrictions, malware checks and private storage; suggested content shall enter research/review only. | A malicious upload is rejected or quarantined; attachment links require authorized ticket access. |
| SUP-28 Settings | Preference changes shall explicitly invalidate affected recommendation/schedule/calculation contexts. | Change time zone and verify future reminders move correctly without altering birth UTC history. |
| SUP-29 Monitoring | Telemetry shall redact secrets and birth details; alerts shall identify failures by internal correlation ID. | Inject a failure and confirm alert delivery without sensitive payloads. |
| SUP-30 QA | Test evidence shall identify requirement IDs, fixture versions, expected/actual results and release commit. | A failed fixture blocks release unless an authorized, documented exception is within allowed policy. |
| SUP-31 Operations | Rollback shall include compatible configuration/content pointers and safe migration handling. | Restore rehearsal demonstrates recovery and reapplies deletion/rights restrictions. |
| SUP-32 Accessibility | Daily reading, profile entry and account recovery shall remain usable by keyboard and screen reader at enlarged text sizes. | At 360 px and 200% text zoom, essential controls and Sanskrit/Tamil reading remain accessible. |
| SUP-33 Quality | Performance tests shall record dataset, hardware, network profile, concurrent load and cold/warm state. | Report separates cached reads, fresh calculations and third-party delivery latency. |
| SUP-34 Templates | Template variables shall be allowlisted and escaped; templates shall be versioned and approved in each supported language. | Missing translation never causes an unreviewed generated devotional message. |
| SUP-35 Policies | Published policies shall carry version and effective date; consent records shall reference the applicable version. | Export identifies accepted policy versions and optional consent changes. |

## 8. Calculation contracts and uncertainty handling

### 8.1 Numerical representation — CALC-01

Store normalized longitude as integer milli-arc-seconds (mas). A full circle is 1,296,000,000 mas; one sign is 108,000,000; one Nakshatra is 48,000,000; one Pada is 12,000,000. Round half up when converting the engine output to storage units, then normalize modulo a full circle. Classification uses integer division:

```text
L = normalized sidereal longitude in integer mas
raasi_index = (L // 108000000) + 1
nakshatra_index = (L // 48000000) + 1
pada = ((L % 48000000) // 12000000) + 1
navamsa_zero_based_sign = (L // 12000000) % 12
```

Displayed sign-relative degrees/minutes/seconds shall truncate the stored mas value to whole seconds. Decimal values such as 13.333 degrees in reference tables are display approximations, not authoritative boundaries. Use exactly 48,000,000 mas for the first Nakshatra boundary. Source wording about “unrounded value” conflicts with its storage rule at sub-mas boundaries; GAP-01 requires a documented resolution.

Boundary fixtures shall cover every sign, Nakshatra and Pada transition at boundary minus 1 mas, the exact boundary and boundary plus 1 mas; wrap at 360 degrees; and conversion values immediately on either side of a half-mas rounding threshold. Exact boundaries belong to the interval beginning there.

### 8.2 Birth-input uncertainty — CALC-02

A local birth date shall be interpreted using the birthplace's time zone and historical rules, not the user's current device zone. An unknown time means the full local date, which need not be 24 hours. An approximate time means an explicit interval rather than a free-text label alone. Evaluate all relevant Moon transitions in the interval, handling the 360-degree wrap. Endpoints alone may summarize only after the implementation establishes that no intermediate transition is missed.

Return separate candidate sets and certainty flags for Raasi, Nakshatra and Pada. Do not compute an exact Lagna, house placement or D9 from an unknown time. A user-requested midpoint approximation shall require an explicit action and label every dependent result approximate; it shall not overwrite the original uncertainty.

If all possible times share one Nakshatra, return a common Dasha lord sequence with date/balance ranges. If Nakshatra changes, return candidate sequences instead of a single exact timeline. The two-hour time-risk indicator and one-degree longitude-risk indicator are separate requirements and shall have distinct explanations.

### 8.3 Calculation result envelope — CALC-03

Each result shall include a calculation ID, input snapshot/hash, instant or input interval, birthplace coordinates where relevant, display time zone, applied offset, convention ID/version, ayanamsha name/value, node type, relevant house/sunrise/year rules, engine and ephemeris versions, calculation timestamp, certainty and warnings. Proposed additional reproducibility fields are time-zone database version, reference-data version and rule-table versions.

Stored birth runs are exact historical artifacts, not a cache of arbitrary current positions. Current position calculations shall not use rounded time bins. Panchang day caching is permitted with the complete key in SUP-18. A stored historical run may be reproduced only when the required engine/data versions remain available; retention of those versions is an operational requirement.

### 8.4 Dasha arithmetic — CALC-04

Use the fixed nine-lord cycle and durations from M05. Calculate the fraction remaining in the birth Nakshatra using integer numerator/denominator until date conversion. Calendar-year addition is the source default, but it does not specify fractional years, fractional months, leap-day handling, interval inclusion, time zone used for date display, or allocation of rounding residuals. These must be approved as one Dasha arithmetic contract before AC-05.1/2 can be certified.

The actual beginning of the birth Mahadasha precedes birth except at an exact Nakshatra start. An Antardasha calculation shall use the complete parent period and identify the portion remaining at birth; dividing only the remaining balance into nine full-cycle subperiods is not acceptable. Proposed internal intervals are start-inclusive/end-exclusive; displayed dates must explain the boundary convention.

The source's 20 May 2113 reference end date exceeds the 1900–2100 calculation range. Distinguish supported astronomical input dates from derived timeline dates in GAP-02. The inferred 31 March 2003 date and unresolved month arithmetic cannot serve as a verified birth-instant fixture.

### 8.5 Panchang and planetary verification — CALC-05

Use Drik Tamil as the baseline convention; complete and independently validate the specified regional conventions before launch. Define month system, day boundary, sunrise standard, coordinate precision, transition solver, time-scale conversion and rounding. Root-finding shall identify all relevant daily transitions to the accuracy needed for the one-minute acceptance threshold. Missing sunrise or moonrise is a valid result, not zero or midnight. A window requiring sunrise cannot be fabricated when sunrise is absent.

Use the shortest angular Sun–planet separation for combustion. The source does not settle orb equality, stationary-speed threshold or dignity precedence when labels overlap; these belong in versioned convention rules. Nodes remain opposite and non-combust; true-node direction comes from the selected engine's speed. Eclipse flags require independently supported event data; generic proximity is insufficient.

Independent comparison fixtures shall align time scales, geocentric/topocentric conventions, apparent/true positions, ayanamsha and node choice before measuring errors. Internal precision, printed display precision and independent-source accuracy are different quantities and shall be reported separately.

## 9. Data specification and integrity constraints

Appendix C supplies the baseline entities. The following constraints make those entities implementable; physical table names remain a design choice.

| Group | Key fields / relationships | Required integrity and lifecycle |
| --- | --- | --- |
| Identity | User → Credential, Session, ConsentRecord, UserRole | Stable IDs; normalized unique login identifiers; hashed credentials/tokens; revocation timestamps; explicit account state |
| Birth profile | Profile → User, Place, ConventionSet | Owner authorization; known/approximate/unknown discriminator; valid coordinate and date ranges; no invented time |
| Place | Names, country/state, coordinates, IANA zone | Disambiguated place selection; preserve input snapshot because place records may change |
| Calculation | CalcRun → Profile version and versioned engine/configuration | Immutable input snapshot; integer longitude fields; explicit uncertainty; no historical overwrite |
| Source | Edition, location conventions, rights, verifier, internal asset | Mandatory provenance; separate reliability and rights status; private scan access; permission expiry |
| Prayer | Stable Prayer → many PrayerVersion records | Stable public identity; one active published version pointer; approved versions immutable |
| Language aid | Translation / transliteration → exact PrayerVersion | Separate scheme/language, status, reviewer and version; dependency invalidation after text change |
| Review | Version, assigned actor, role, checklist, decision | No self-approval; Vedic independent-review constraint; reason for rejection/change |
| Recommendation | RuleVersion, content version, profile context, local date, reason | Historical explanation retained; current visibility gates enforced when opening |
| Reading | User, Prayer, version, verse/section, updated time | Unique ownership keys; defined cross-device conflict policy; changed-version notice |
| Reminder | User, zone, local time, days, channel, status, version | Consent, quiet hours and deduplication; no full canonical text in messages |
| Festival | Rule, convention, region → verified occurrence | Reference source and verification year; changed-date history |
| Commerce | Subscription, Order, Payment, Refund, Invoice, Entitlement | Money in integer minor units; currency; unique provider IDs/idempotency keys; immutable transaction evidence |
| Audit | Actor, action, object/version, permitted diff, timestamp, hash chain | Append-only; role-limited; secrets redacted; retained according to approved schedule |

**DATA-01:** All timestamps used for events shall be stored as UTC instants; preserve local date/time and zone where they are part of the domain input. Birth dates and festival dates are not interchangeable with UTC timestamps.

**DATA-02:** Store public and private data separately at the access layer. Search indexes, caches, exports and object storage shall obey the same visibility and deletion decisions as the primary database.

**DATA-03:** Optimistic version checks shall prevent lost edits to profiles, drafts and settings. Multi-record changes such as publication, entitlement activation and reset-token use shall be transactional or use a documented durable compensation mechanism.

**DATA-04:** Unpublish/archive shall preserve permitted provenance and audit records without continuing public distribution. Copyright/rights withdrawal shall override an old bookmark or recommendation's version pointer.

**DATA-05:** NFC normalization occurs before approval; the exact approved normalized canonical payload is hashed. Presentation markup and layout shall not modify that payload. The schema shall support immutable independently approved transliteration versions, which Appendix C does not fully model.

**DATA-06:** Profile deletion and account deletion shall propagate to derived calculations, searchable private content, queued jobs, exports, analytics identifiers and processor copies under the approved retention rules. Legally retained financial records shall be minimized and access restricted. Restore processes shall replay deletion tombstones so erased data is not reactivated.

## 10. External interfaces and API contracts

### 10.1 Client and integration boundaries

| Interface | Data exchanged | Required failure behavior |
| --- | --- | --- |
| Web/PWA ↔ FastAPI | Authenticated JSON, content, calculations, user actions | Stable errors, loading/empty states, no secret client keys |
| Place/time-zone service | Search query, coordinates, IANA zone | Show ambiguity; support validated manual coordinates; no silent birthplace substitution |
| Ephemeris integration | Time/coordinates/configuration → astronomical values | Fail explicitly; record versions; no approximate fallback disguised as validated output |
| Email/SMS/push | Contact/device destination and approved template variables | Retry with deduplication, delivery status and consent recheck |
| Payment gateway, launch | Order amount/currency, tokenized checkout, signed events | Pending state until authoritative confirmation; reconciliation after timeout |
| Object storage | Approved public assets and private evidence | Separate authorization rules; signed limited-lived access where applicable |
| Monitoring/analytics | Redacted operational events | Bounded queues; telemetry failure does not expose data or change a calculation |

Specific gateway, place provider, email/SMS provider and monitoring products are procurement/design decisions. The chosen stack is FastAPI, Next.js/React PWA, PostgreSQL, Redis/jobs and S3-compatible storage; no specific vendor subscription is implied by this SRS.

### 10.2 API conventions — INT-01 to INT-06

- **INT-01:** Use a versioned API namespace such as `/api/v1`; Appendix F paths are representative resources, not a complete OpenAPI contract. Produce an OpenAPI specification before frontend/backend contract freeze.
- **INT-02:** Error responses shall include a stable code, safe message, correlation ID and optional field errors. Suggested codes include `VALIDATION_FAILED`, `AUTH_REQUIRED`, `FORBIDDEN`, `TIME_AMBIGUOUS`, `CALCULATION_UNAVAILABLE`, `CONTENT_UNAVAILABLE`, `ENTITLEMENT_REQUIRED`, `VERSION_CONFLICT`, and `RATE_LIMITED`. Use HTTP semantics consistently; do not reveal protected object existence.
- **INT-03:** List endpoints shall support bounded pagination, deterministic sorting and allowlisted filters. Exact default/max page sizes are design parameters to approve before load tests.
- **INT-04:** Every private endpoint shall authorize ownership/role; every premium endpoint shall authorize entitlement; every content endpoint shall enforce publication, rights and restriction policy. UI feature flags are not authorization.
- **INT-05:** Mutating retriable financial endpoints shall accept idempotency keys and reject reuse with a different payload. Admin edits shall carry expected version. No state-changing operation shall be implemented as a GET.
- **INT-06:** Never place passwords, reset tokens, full birth inputs or gateway secrets in URLs, telemetry or error details. Client-side storage and cookie/token strategy shall undergo security review.

| API family | Minimum request / response contract | Delivery |
| --- | --- | --- |
| Authentication | Login identifier, credential/OTP, locale; session or generic recovery acknowledgement | launch |
| Profile | Birth date, certainty, optional time/window, place/offset, convention; saved revision and calculation status | launch |
| Raasi/Nakshatra | Authorized profile or validated calculation context; candidate sets, certainty, basis and warnings | launch |
| Prayers/search | Query/filters/page; visible records with stable ID, version, language availability and source attribution | launch |
| Recommendations | User context/local date; maximum one primary and three optional, rule/version/reason/source | launch |
| Bookmarks/progress | Prayer/version/anchor and client revision; accepted server revision and sync state | launch |
| Reminders | Schedule, zone, consented channel, active flag; ID/version/next occurrence | launch |
| Planetary/Dasha/Panchang | Date/place/profile and approved convention; structured result envelope | launch |
| Orders/payments | Plan ID and idempotency key; server-priced order, currency, checkout reference and state | launch |
| Webhooks | Provider event ID, signature and payload; durable acknowledgement after safe processing/queueing | launch |
| Admin review/publish | Target version, action, checklist/reason and expected revision; transition/audit reference | launch onward |
| Data rights | Authenticated export/deletion request; job/reference/status and authorized delivery | launch |

A final design shall add missing lifecycle endpoints, such as export status, reminder listing, notification opt-out and review transitions, without changing scope or skipping authorization.

## 11. State transitions and asynchronous operations

### 11.1 Content lifecycle

```mermaid
flowchart TD
  A[Draft] --> B[Submitted]
  B --> C[In review]
  C --> D[Needs changes]
  D --> A
  C --> E[Approved]
  C --> F[Rejected version]
  E --> G[Published]
  G --> H[Superseded or archived]
```

Each arrow shall require authorized role, required evidence, expected version and durable audit. A published correction creates another draft version, leaving the old approved payload immutable. Rejection is terminal for that version. Approval and publication are distinct states; public access requires both review completion and publication. Whether all missing translations block publication, or only supplied translations require approval, is resolved in GAP-06.

### 11.2 Financial lifecycle

Orders progress from CREATED to PENDING and then a confirmed result. FAILED/CANCELLED versus late provider success requires a reconciliation policy; the implementation shall not discard an authoritative late event merely because the browser timed out. Payment, subscription and refund states are separate concepts.

Proposed subscription states are PENDING, ACTIVE, CANCEL_AT_PERIOD_END, PAST_DUE, GRACE and EXPIRED. Proposed refund states are REQUESTED, APPROVED, SUBMITTED, SUCCEEDED and FAILED. These labels are design proposals, not an approved refund policy. A refund shall reference its original payment; total successful refunds cannot exceed the captured amount. Cancellation stops renewal but preserves access to the policy-defined end. Grace behavior remains blocked by GAP-03.

### 11.3 Job processing — OPS-01

Jobs shall have stable IDs, schedule/version references, bounded retries, deduplication, last-error metadata and a terminal failed/dead-letter state. Retry schedules and queue capacity are deployment decisions. Payment events, notification occurrences and deletion jobs shall be idempotent. A retry shall recheck current authorization/consent/rights where applicable. Operators shall have a permission-controlled way to inspect and safely retry failures.

### 11.4 Recommendation reproducibility

The calculation is deterministic for a fixed snapshot, not merely a profile and date when history or preferences differ. The snapshot shall include rule/content versions, relevant profile and preference revisions, convention/calendar version, local date, and repetition-history state. This clarification is necessary because “already recited” and skip actions can change selection within a day.

## 12. Security, privacy and operational requirements

**SEC-01 — Authentication:** Preserve M01 token lifetime and throttling requirements; examples such as admin idle timeout require configuration approval. Mandatory staff 2FA shall apply to all admin/reviewer login routes, including recovery and federated login where enabled. Recovery shall not bypass second-factor policy.

**SEC-02 — Authorization:** Apply least privilege, field-level controls and separation of duties. Subscription and restricted-tradition permissions shall remain independent; paying cannot establish initiation eligibility. Support impersonation is disabled until D-18 is decided and implemented with read-only scope, reason, timeout and audit.

**SEC-03 — Data protection:** Encrypt transport, production databases, private object storage and backups. Secrets shall reside in a secrets manager and be rotated under a documented process. Production data shall not be copied into development without approved minimization/de-identification. Logs shall exclude passwords, token values, card data and unnecessary birth details.

**SEC-04 — Threat testing:** Include account enumeration, credential stuffing, broken object authorization, self-approval, draft leakage, template injection, SQL injection/XSS/CSRF, webhook spoofing/replay, stale entitlement, source-object exposure and notification unsubscribe races. No open critical/high penetration-test finding may remain at launch.

**OPS-02 — Privacy/legal obligations:** Maintain an approved register containing jurisdiction, obligation, effective date, trigger, deadline, authority/source and accountable owner. Configure notices, consent, data-rights deadlines, incident escalation and retention from that register. The plan's legal dates and 72-hour statement are not sufficient implementation evidence. Before launch, counsel shall identify which obligations apply at launch and which later changes require scheduled implementation.

**OPS-03 — Minors:** launch shall enforce the plan's 18+ age declaration while verifiable parental consent is unavailable. Family profiles in launch introduce data subjects who may differ from the account holder; their consent/minor handling requires a dedicated approved flow before collection. Do not treat the subscriber's consent as automatically sufficient for every family member.

**OPS-04 — Retention:** Appendix E remains draft. Configure a separate retention period and legal-hold rule per category; do not hard-code illustrative values as law. Logs and backups are included in deletion planning. Report completion only to the extent verified; distinguish primary-store erasure from scheduled backup rotation and lawful retention.

**OPS-05 — Availability and recovery:** Use development, staging and production separation; reversible migrations; staged rollout; health checks; daily full/hourly incremental backups; quarterly restore rehearsal; and an on-call escalation path. The example four-hour RTO and one-hour RPO need approval before contractual use.

**OPS-06 — Content incidents:** Provide an authorized emergency unpublish action that immediately removes an item from public read/search/recommendation surfaces, records why, and starts review. It shall not silently edit canonical text. Historical evidence remains subject to retention and rights policy.

## 13. Non-functional verification plan

The targets below are inherited unless explicitly labeled proposed. Load model, test devices, network profile and library size shall be recorded so results are reproducible.

| ID | Requirement / target | Verification and open detail |
| --- | --- | --- |
| NFR-01 | Dashboard p75 <2 s on 4G | Measure usable primary content on representative 360 px mobile viewport; define network/device profile and measurement event before testing |
| NFR-02 | Cached API p95 <500 ms; fresh calculation <2 s | Report each endpoint family separately and distinguish server time from network time |
| NFR-03 | Search p95 <500 ms; expected prayer in top 5 for 30 known queries | Freeze multilingual fixture corpus and record content size/index version |
| NFR-04 | 99.5% monthly availability | Define monitored routes and outage/exclusion policy; 30-day month permits about 3 h 36 m downtime under a simple all-minutes measure |
| NFR-05 | Plan for 100,000 registered / 10,000 daily users | DAU is not concurrency; approve peak requests/sec, simultaneous sessions and job volume before capacity sign-off |
| NFR-06 | Engine ≤0.001° from engine ephemeris; independent initial target 0.01° with documented conventions | Use fixed, confirmed instants and independent reference evidence; do not substitute circular self-comparison |
| NFR-07 | Panchang transitions within 1 minute | Compare selected convention and region against approved reference for all relevant transitions |
| NFR-08 | Reset email within 2 minutes in 95% of cases | Separate provider acceptance from mailbox receipt and disclose delivery measurement method |
| NFR-09 | Reminder timing within 60 s in 99% of cases | Source target needs definition of dispatch versus actual delivery; OS/network limitations require GAP-09 resolution |
| NFR-10 | Bookmark/progress sync within 10 s across two devices | Measure online devices and version-conflict behavior; offline sync policy separately approved |
| NFR-11 | Payment entitlement within 10 s in sandbox; general change propagation ≤60 s | Measure from verified webhook receipt; include cache invalidation and duplicate events |
| NFR-12 | Alert within 5 minutes of threshold crossing | Threshold, observation window and routing require approved configuration |
| NFR-13 | WCAG 2.1 AA target; 360 px responsive; non-color status indicators | Automated checks plus keyboard, screen reader, text enlargement and Tamil/Devanagari manual review |
| NFR-14 | Latest two Chrome/Edge/Safari/Firefox versions | Pin actual tested versions per release; native Android 9+/iOS 15+ baseline reassessed at launch |
| NFR-15 | Reproducible versioned outputs and immutable approved content | Replay fixtures and hash checks; review retention of engine/reference assets |
| NFR-16 | Restore quarterly; proposed RTO 4 h / RPO 1 h | Record achieved restore time/data-loss window; targets remain provisional until approved |

## 14. Decision and discrepancy register

### 14.1 Source decisions

D-01 Lahiri, D-03 outer-planet hiding, D-04 combustion table, D-06 day-range uncertainty, D-07 calendar-year arithmetic, D-10 Drik and D-19 complete web/PWA + Android/iOS launch are source defaults subject to change control. D-08 is closed. D-21 appears both as a decision needing confirmation and a resolved default; retain neutral wording and obtain advisor/product sign-off rather than treating the discrepancy as permission for predictions.

| Source ID | Required decision / confirmation | Owner / gate |
| --- | --- | --- |
| D-02 | Mean/true node; source default mean if test inconclusive | Tradition advisor / M03 |
| D-05 | Whole-sign versus optional Sripati/Bhava Chalit | Tradition advisor / M07 |
| D-09 | Tamil transliteration scheme | Language reviewers / M12 |
| D-11 | Gateway | Product and finance / launch |
| D-12 | Plans, prices, final limits, lifetime option | Product/business / launch |
| D-13 | Refunds, renewal grace and separate deletion grace | Business/legal / deletion before launch; commerce before launch |
| D-14 | Age and parental consent policy | Legal / M01 |
| D-15 | Residency and processor locations | Legal/engineering / infrastructure |
| D-16 | Restricted/initiatory content policy | Tradition advisor / M09 publication |
| D-17 | Parihara scope | Product/advisor / launch |
| D-18 | Support impersonation | Security / relevant M23 functionality |
| D-20 | Offline access and rights/revocation policy | Product/rights / launch |
| D-22 | Sunrise standard | Tradition advisor / M18 |

### 14.2 SRS gaps requiring explicit resolution

| ID | Issue in baseline / missing behavior | Proposed resolution, not yet approved | Gate |
| --- | --- | --- | --- |
| GAP-01 | Integer mas rounding versus “sign from unrounded value” | Make normalized stored mas authoritative; document quantization and half-mas boundary behavior | Engine contract |
| GAP-02 | 1900–2100 range versus reference Dasha end in 2113 | Apply range to astronomical inputs; permit derived timeline dates beyond it, with explicit supported output range | M05 acceptance |
| GAP-03 | 3-day expiry grace versus period-end downgrade; deletion grace also shares D-13 | Separate cancellation, failed-renewal grace, refund revocation and deletion policies; approve access-state truth table | launch deletion / launch commerce |
| GAP-04 | Partial Mahadasha and fractional calendar arithmetic incomplete | Approve fractional-year/month rule, leap-day treatment, parent start derivation, rounding residual allocation and endpoint convention | Dasha golden tests |
| GAP-05 | Sanskrit-only required fields conflict with Tamil-origin Prabandham/bhajan possibilities | Either restrict initial canonical corpus to Sanskrit or approve language-neutral canonical text fields; never manufacture Sanskrit originals | Content schema |
| GAP-06 | Public “APPROVED” content versus separate PUBLISHED state; translation approvals versus missing-translation fallback | Require published approved version; only actually displayed language aids must be approved; permit absent translation with notice | Publication workflow |
| GAP-07 | Release sequencing conflict resolved by the complete-launch decision; festival evidence remains required | Verified festival occurrences, rules and reminders must be ready before launch | Content lead / tradition advisor |
| GAP-08 | Dashboard sequencing conflict resolved; calculation dependencies remain | All cards require tested loading/empty/error states and validated sunrise/calendar inputs before launch | Engineering / QA |
| GAP-09 | Guaranteed reminder arrival ignores external delivery limits and DST choices | Measure server dispatch separately; approve quiet-hour postponement, skipped/repeated local-time and device-zone policy | M15 |
| GAP-10 | Antardasha delivery timing resolved: required at launch | Finish arithmetic, entitlements, neutral wording and acceptance evidence | Engineering / product |
| GAP-11 | Family profiles required at launch; limits and downgrade handling remain open | Approve limits under D-12, consent and downgrade rules without data loss | Product / privacy lead |
| GAP-12 | No-ads premium wording without advertising specification | Do not infer an ad platform; decide whether all releases are ad-free until separately scoped | Commercial copy |
| GAP-13 | Source reference profile inferred, other 19 profiles absent | Acquire confirmed source inputs and independent fixtures; use supplied longitudes only for arithmetic consistency tests | Sprint 0 / validation |
| GAP-14 | Stationary “one day” lacks threshold; combustion equality and dignity overlap undefined | Version precise thresholds/precedence and validate advisor-approved examples | M04 |
| GAP-15 | “One region” unspecified; current Panchang location not distinguished from birthplace | Select launch region/reference; store chosen calendar location separately from birth and device locations | M18 |
| GAP-16 | Notification fallback language, repetition window, recommendation tie-break and “no eligible general prayer” behavior missing | Approve deterministic ranking/history window and reviewed fallback/empty-state copy | M08/M15 |
| GAP-17 | Rights expiry, cached offline copies and content-version withdrawal interaction incomplete | Enforce online withdrawal immediately; define lawful offline expiry/revalidation without claiming instant deletion of disconnected copies | Content / launch offline |
| GAP-18 | Legal dates, licence price/route, store billing, historical time-zone assertions need primary confirmation | Record verified applicable sources at launch/procurement gates; do not hard-code source narrative as current fact | Relevant release gate |
| GAP-19 | Retention periods, peak load, DR targets and provider choices remain examples/unset | Approve operational configuration and measurable load model | Production readiness |
| GAP-20 | Family consent, native billing, extended Dasha/vargas only high-level | Write separate detailed feature specifications before implementation; avoid extrapolating D9 to other vargas | launch |

None of these issues authorizes silently expanding or deleting the source scope. Track them as decisions with owner, due date, evidence and approved outcome.

## 15. Test strategy, traceability and release acceptance

### 15.1 Verification levels — QA-01

1. **Unit:** integer angular classifications, normalizing/truncating, Dasha fractions and date boundaries, permission predicates, state transitions and entitlement evaluation.
2. **Reference:** confirmed planetary fixtures against the ephemeris, JPL comparison and two independent Kundli programs under aligned settings; 20 reference profiles; Panchang fixtures from the approved convention.
3. **Integration:** database transactions, job retries, notifications, consent revocation, rights withdrawals, provider webhooks/reconciliation, object authorization and audit durability.
4. **End-to-end:** UC-01–UC-13 in all relevant user journeys, including error paths and attempts to bypass the UI through direct API calls.
5. **Content:** source completeness, reviewer independence, rights checks, byte/hash equality, approved translation linkage and no-predictions copy review.
6. **Quality:** Tamil/English usability, Devanagari shaping, IAST search, accessibility, supported browser/device matrix, security and measured load/restore tests.

Phrase scans are a supporting control, not proof of safe copy. Human reviewers shall approve all explanatory/recommendation/payment copy. Scans shall never automatically rewrite canonical text; concerns about an authentic text's claims require editorial/policy review.

### 15.2 Core acceptance scenarios

| Test ID | Given / when | Required result | Trace |
| --- | --- | --- | --- |
| AT-01 | Unknown birth time and Moon changes Nakshatra that date | Candidate Nakshatras; no exact single Dasha; no invented noon time | FR-02.2, BR-02.1, SUP-06 |
| AT-02 | Moon at 1,181,588,000 mas | Kumbha, Purvabhadra, Pada 3 | M06, Appendix D.2 |
| AT-03 | Longitude immediately before/exactly at each boundary | Correct integer interval; truncated display never falsely enters next sign | FR-03.15, CALC-01 |
| AT-04 | Missing provenance, rights or independent Vedic review | Publication blocked with actionable field/gate errors | R1/R2, M10/M11 |
| AT-05 | Researcher attempts self-approval or self-publication | Denied and audited; no public record created | FR-11.6, AC-11.3 |
| AT-06 | Language switch or approved translation missing | Original canonical bytes unchanged; missing-language notice | R5, M12 |
| AT-07 | Rule not approved or linked content withdrawn | Rule cannot activate / prayer excluded from recommendations | R7, M08, SUP-10 |
| AT-08 | Content and rule snapshots fixed | Same recommendation order and explanation, including history snapshot | AC-08.2, Section 11.4 |
| AT-09 | Password reset succeeds while old devices remain signed in | Old sessions rejected on next call; reset link unusable again | FR-01.12, AC-01.3 |
| AT-10 | Free account calls a premium endpoint directly | Forbidden without leaking paid response body | AC-22.2 |
| AT-11 | Forged, duplicate or delayed payment webhook | Forged rejected; duplicate no duplicate grant; delayed event reconciled | M21, SUP-21 |
| AT-12 | Notification is queued, then user opts out | No dispatch after effective opt-out; history records suppression | AC-15.2, SUP-15 |
| AT-13 | Source permission expires while prayer is indexed/bookmarked | Public access and snippets withdrawn; bookmark provides neutral unavailable state | M10, SUP-09/10/20 |
| AT-14 | Account deletion completes, then backup is restored | Deletion restrictions replayed; erased personal data not restored to active service | AC-25.2, DATA-06 |
| AT-15 | Panchang date has midnight transitions or no sunrise | Accurate dated segments; dependent unavailable windows not invented | M18, CALC-05 |
| AT-16 | Profile/convention edited after stored calculation | New run created; prior run preserves inputs and versioned basis | BR-02.3, BR-03.1 |
| AT-17 | Premium user cancels renewal | Access and renewal follow approved policy truth table; no new debit after cancellation takes effect | FR-21.7, GAP-03 |
| AT-18 | Content correction changes verse numbering | New reviewed version, updated language/audio review status and safe reading-progress handling | M11/M12/M13/M16 |

### 15.3 Traceability rules — QA-02

Each FR/BR shall map to one or more tests and an owner. This SRS preserves original identifiers rather than renumbering them. The source module index maps all 35 modules to priority/release; SUP-01–SUP-35 add one explicit module-level implementation and acceptance contract each. UC and AT tables provide cross-module traceability. They are not a claim that every detailed test has already been written or passed.

The engineering tracker shall contain: requirement ID, baseline/source section, dependency milestone, decision dependency, implementation ticket, test IDs, test result, evidence link and approver. Keep test fixtures versioned independently from generated outputs. An implementation-generated expected value cannot count as independent reference evidence.

### 15.4 Complete release exit criteria — QA-03

All M01–M35 and their specified capabilities shall pass applicable acceptance criteria on the relevant web/mobile/admin surfaces before public release. No module may be omitted because of its former release grouping.

- All supported languages, full dashboard, calculations, charts, audio, festivals, family profiles and approved Parihara are tested with source/rights/reviewer evidence.
- Every blocking decision and GAP entry has an approved resolution, accountable owner and evidence; release timing changes alone do not resolve calculation, consent, legal or commercial contracts.
- At least 50 rights-cleared, reviewed prayers are published; canonical content and language aids meet publication rules.
- Commerce gates, sandbox/reconciliation tests, native billing and server-side entitlements pass; prices, limits, grace and refunds are approved.
- Web, Android and iOS builds pass acceptance, accessibility, security, performance, backup/restore and operational checks. No high/critical security findings remain.
- Repository/domain/store ownership references, signed-build evidence and store approval are recorded without secrets. Release lead owns packaging/store readiness; project owner owns final release acceptance.
- Website and approved store applications are coordinated for one public launch. Normal maintenance and security updates continue afterward.
## 16. Source appendices A–L

The following appendices are reproduced from the supplied plan for reference and traceability. Draft tables, inferred dates, research items, historical VERIFIED labels and unresolved policies retain their original status. Section 14 identifies conflicts and required clarifications. Appendix H's reference to Section 4 means the source plan's decision register, summarized in this SRS Section 14; Appendix J's external research document is unavailable. The final checklist is a source planning checklist, not a report of completed work.


## Appendix A. Reference Data

### A.1 Twelve Rashis (sidereal)

| # | Sanskrit | Tamil (common) | English | Lord | Element | Modality | Span (degrees) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Mesha | Mesham | Aries | Mars | Fire | Movable | 0 to 30 |
| 2 | Vrishabha | Ritham | Taurus | Venus | Earth | Fixed | 30 to 60 |
| 3 | Mithuna | Mithunam | Gemini | Mercury | Air | Dual | 60 to 90 |
| 4 | Karka | Kadagam | Cancer | Moon | Water | Movable | 90 to 120 |
| 5 | Simha | Simmam | Leo | Sun | Fire | Fixed | 120 to 150 |
| 6 | Kanya | Kanni | Virgo | Mercury | Earth | Dual | 150 to 180 |
| 7 | Tula | Thulam | Libra | Venus | Air | Movable | 180 to 210 |
| 8 | Vrischika | Viruchigam | Scorpio | Mars | Water | Fixed | 210 to 240 |
| 9 | Dhanu | Dhanusu | Sagittarius | Jupiter | Fire | Dual | 240 to 270 |
| 10 | Makara | Makaram | Capricorn | Saturn | Earth | Movable | 270 to 300 |
| 11 | Kumbha | Kumbam | Aquarius | Saturn | Air | Fixed | 300 to 330 |
| 12 | Meena | Meenam | Pisces | Jupiter | Water | Dual | 330 to 360 |

Tamil and regional spellings must be confirmed by a language reviewer **\[RESEARCH\]**.

### A.2 Twenty-seven Nakshatras (sidereal)

Each spans 13 degrees 20 minutes (13.3333). Each Pada spans 3 degrees 20 minutes (3.3333). Deities are commonly cited and vary by tradition; each must be verified by a reviewer **\[RESEARCH\]**.

| # | Nakshatra | Start | End | Dasha lord | Deity (commonly cited) |
| --- | --- | --- | --- | --- | --- |
| 1 | Ashwini | 0.000 | 13.333 | Ketu | Ashwini Kumaras |
| 2 | Bharani | 13.333 | 26.667 | Venus | Yama |
| 3 | Krittika | 26.667 | 40.000 | Sun | Agni |
| 4 | Rohini | 40.000 | 53.333 | Moon | Brahma (Prajapati) |
| 5 | Mrigashira | 53.333 | 66.667 | Mars | Soma |
| 6 | Ardra | 66.667 | 80.000 | Rahu | Rudra |
| 7 | Punarvasu | 80.000 | 93.333 | Jupiter | Aditi |
| 8 | Pushya | 93.333 | 106.667 | Saturn | Brihaspati |
| 9 | Ashlesha | 106.667 | 120.000 | Mercury | Nagas |
| 10 | Magha | 120.000 | 133.333 | Ketu | Pitris |
| 11 | Purva Phalguni | 133.333 | 146.667 | Venus | Bhaga |
| 12 | Uttara Phalguni | 146.667 | 160.000 | Sun | Aryaman |
| 13 | Hasta | 160.000 | 173.333 | Moon | Savitr |
| 14 | Chitra | 173.333 | 186.667 | Mars | Tvashtar |
| 15 | Swati | 186.667 | 200.000 | Rahu | Vayu |
| 16 | Vishakha | 200.000 | 213.333 | Jupiter | Indragni |
| 17 | Anuradha | 213.333 | 226.667 | Saturn | Mitra |
| 18 | Jyeshtha | 226.667 | 240.000 | Mercury | Indra |
| 19 | Mula | 240.000 | 253.333 | Ketu | Nirriti |
| 20 | Purvashadha | 253.333 | 266.667 | Venus | Apah |
| 21 | Uttarashadha | 266.667 | 280.000 | Sun | Vishvedevas |
| 22 | Shravana | 280.000 | 293.333 | Moon | Vishnu |
| 23 | Dhanishta | 293.333 | 306.667 | Mars | Vasus |
| 24 | Shatabhisha | 306.667 | 320.000 | Rahu | Varuna |
| 25 | Purvabhadra | 320.000 | 333.333 | Jupiter | Aja Ekapada |
| 26 | Uttarabhadra | 333.333 | 346.667 | Saturn | Ahirbudhnya |
| 27 | Revati | 346.667 | 360.000 | Mercury | Pushan |

Abhijit (a 28th Nakshatra in some lists) is not used in Raasi, Nakshatra or Dasha calculation. Its use as a Muhurta window in M18 is a convention matter.

### A.3 Pada and Navamsa mapping

The four Padas of each Nakshatra map to consecutive signs in the continuous Navamsa cycle: Ashwini Pada 1 is Aries, and Revati Pada 4 is Pisces (27 Nakshatras times 4 Padas is 108 divisions, which is 9 full cycles of 12 signs). Formula: D9 sign index = floor(sidereal longitude / 3 degrees 20 minutes) mod 12, counting from Aries as 0. The lookup table is generated from this formula and reviewed, not entered by hand.

### A.4 Planetary dignities

| Planet | Exalted | Debilitated | Own sign(s) | Moolatrikona (commonly cited) |
| --- | --- | --- | --- | --- |
| Sun | Aries | Libra | Leo | Leo 0 to 20 |
| Moon | Taurus | Scorpio | Cancer | Taurus 4 to 20 |
| Mars | Capricorn | Cancer | Aries, Scorpio | Aries 0 to 12 |
| Mercury | Virgo | Pisces | Gemini, Virgo | Virgo 16 to 20 |
| Jupiter | Cancer | Capricorn | Sagittarius, Pisces | Sagittarius 0 to 10 |
| Venus | Pisces | Virgo | Taurus, Libra | Libra 0 to 15 |
| Saturn | Libra | Aries | Capricorn, Aquarius | Aquarius 0 to 20 |
| Rahu, Ketu | Tradition-dependent | Tradition-dependent | Tradition-dependent | Not applicable |

Nodes show no dignity until a tradition is chosen **\[RESEARCH\]**. Moolatrikona limits differ between texts; the advisor confirms them.

### A.5 Natural friendship (sign relation)

Parashari natural friendship, relative to the sign lord. Temporary and compound friendship are not used. The advisor confirms the table **\[RESEARCH\]**.

| Planet | Friends | Neutrals | Enemies |
| --- | --- | --- | --- |
| Sun | Moon, Mars, Jupiter | Mercury | Venus, Saturn |
| Moon | Sun, Mercury | Mars, Jupiter, Venus, Saturn | None |
| Mars | Sun, Moon, Jupiter | Venus, Saturn | Mercury |
| Mercury | Sun, Venus | Mars, Jupiter, Saturn | Moon |
| Jupiter | Sun, Moon, Mars | Saturn | Mercury, Venus |
| Venus | Mercury, Saturn | Mars, Jupiter | Sun, Moon |
| Saturn | Mercury, Venus | Jupiter | Sun, Moon, Mars |

Cross-check against the sample: Sun in Pisces (lord Jupiter) Friendly; Moon in Aquarius (lord Saturn) Neutral; Mars in Sagittarius (lord Jupiter) Friendly; Venus in Aquarius (lord Saturn) Friendly; Saturn in Taurus (lord Venus) Friendly. All match. Mercury in Pisces is "Debilitated", a dignity, which confirms BR-04.1.

### A.6 Vimshottari constants

| Order | Planet | Years |
| --- | --- | --- |
| 1 | Ketu (Ke) | 7 |
| 2 | Venus (Ve) | 20 |
| 3 | Sun (Su) | 6 |
| 4 | Moon (Mo) | 10 |
| 5 | Mars (Ma) | 7 |
| 6 | Rahu (Ra) | 18 |
| 7 | Jupiter (Ju) | 16 |
| 8 | Saturn (Sa) | 19 |
| 9 | Mercury (Me) | 17 |
|  | Total | 120 |

Example: a Moon in Purvabhadra (lord Jupiter) starts in Jupiter, then Saturn, Mercury, Ketu, Venus, Sun, Moon, Mars, Rahu.

## Appendix B. Dosha Information Pages (informational only)

Each page gives the classical definition, the source, and a note that the app does not treat a dosha as a problem. Candidates, researched first **\[RESEARCH\]**: Manglik/Kuja, Kala Sarpa, Nadi, Bhakoot, Pitru, Guru Chandal, Grahan, Shrapit, Kemadruma, Angaraka, Gand Mool. Neutral wording, source and tradition labels, no fear language, no remedy marketing (BR-17.1).

## Appendix C. Data Model (core entities)

**Users and access.** User (id, name, email, mobile, status, language\_pref, created\_at); Credential (user\_id, password\_hash, algo, updated\_at); Session (id, user\_id, device\_info, ip\_hash, created\_at, revoked\_at); VerificationToken (id, user\_id, type, token\_hash, expires\_at, used\_at); Role; UserRole (user\_id, role\_id, granted\_by); ConsentRecord.

**Profiles.** Profile (id, user\_id, relation, dob, birth\_time, birth\_time\_status, window\_start, window\_end, place\_id, utc\_offset\_override, convention\_set\_id); Place (id, name\_i18n, state, country, lat, lon, tz\_id).

**Calculation.** ConventionSet (id, version, ayanamsha, house\_system, combustion\_orbs\_json, node\_type, year\_rule, effective\_from); CalcRun (id, profile\_id, inputs\_hash, convention\_id, engine\_version, ephemeris\_version, created\_at, outputs\_json); PlanetPosition (calc\_run\_id, planet, sidereal\_long\_mas, tropical\_long\_mas, speed, rashi, pada, nakshatra, retro, combust, eclipse, dignity, sign\_relation); DashaRun; DashaPeriod; PanchangDay.

**Content.** Source; Prayer (id, content\_type, canonical\_title\_sa, tradition\_id, sampradaya\_id, source\_id, location\_in\_source, recension, restrictions, status, current\_version\_id, length\_category); PrayerVersion (id, prayer\_id, version\_no, canonical\_text\_sa, text\_hash, transliteration\_scheme, status, approved\_by, approved\_at, supersedes\_id); Translation (id, prayer\_version\_id, language, text, status, reviewer\_id, approved\_at); Deity; PrayerDeity; Audio; Review.

**Recommendation.** RecommendationRule; RecommendationLog (id, user\_id, date, prayer\_id, prayer\_version\_id, rule\_id, rule\_version, action).

**Calendar.** Festival (id, name\_i18n, convention\_id, date\_rule\_json, observance\_notes\_i18n, source\_id); FestivalOccurrence (id, festival\_id, year, date, verified\_at).

**Commerce (launch).** Plan; Subscription; Order (with idempotency\_key); Payment; Refund; Invoice; Coupon.

**Other.** Bookmark; ReadingProgress; Reminder; Ticket; AuditLog (id, actor\_id, action, object\_type, object\_id, before\_json, after\_json, ip\_hash, created\_at, prev\_hash, hash); FeatureFlag.

## Appendix D. Test Cases and Reference Data

### D.1 Reference profile TC-REF-01 (from the supplied screenshot)

**Inputs.** The screenshot does not state the birth instant, place or ayanamsha. The Dasha balance and Jupiter end date imply a birth on or about **31 March 2003** (inferred, see D.2). Sun, Moon, Jupiter and outer-planet positions are plausible for that date, but the instant, place and ayanamsha must be confirmed with the source chart before this case is used for pass or fail **\[RESEARCH\]**. Ascendant Taurus 14-50-59 (sidereal) will also help to fix the time and place.

| Planet | Rashi | Longitude | Nakshatra | Pada | Flags |
| --- | --- | --- | --- | --- | --- |
| Asc | Taurus | 14-50-59 | Rohini | 2 |  |
| Sun | Pisces | 16-09-40 | Uttarabhadra | 4 | Direct |
| Moon | Aquarius | 28-13-08 | Purvabhadra | 3 | Direct |
| Mars | Sagittarius | 22-45-21 | Purvashadha | 3 | Direct |
| Mercury | Pisces | 25-39-21 | Revati | 3 | Combust, Direct, Debilitated |
| Jupiter | Cancer | 14-10-49 | Pushya | 4 | Retrograde, Exalted |
| Venus | Aquarius | 10-13-25 | Shatabhisha | 2 | Direct |
| Saturn | Taurus | 29-27-35 | Mrigashira | 2 | Direct |
| Rahu | Taurus | 08-24-15 | Krittika | 4 | Node |
| Ketu | Scorpio | 08-24-15 | Anuradha | 2 | Node |
| Uranus | Aquarius | 07-15-18 | Shatabhisha | 1 | Outer, display only |
| Neptune | Capricorn | 18-39-50 | Shravana | 3 | Outer, display only |
| Pluto | Scorpio | 25-57-14 | Jyeshtha | 3 | Retrograde, outer |

**Verification performed.** The Nakshatra and Pada of all 13 rows were recomputed from the sidereal longitudes with the 13 degrees 20 minutes and 3 degrees 20 minutes divisions and all agree. Rahu and Ketu are exactly 180 degrees apart. These checks prove internal consistency only. They do not confirm the ayanamsha or astronomical accuracy; that needs an ephemeris. Sprint 0 also uses this case to choose the node type (D-02): compute Rahu at the reconstructed instant under mean and true node and see which gives 08-24-15 Taurus.

### D.2 Vimshottari test TC-DASHA-01

**Input.** Moon 28-13-08 Aquarius = 1,181,588 arc-seconds sidereal (Purvabhadra, Pada 3).

**Balance.** Position in the Nakshatra = 29,588 arc-seconds of 48,000, so 18,412 remain (0.3836). 0.3836 x 16 years = 6.137 years = 6 years, 1 month, about 19.4 days. The screenshot shows 6 Y 1 M 20 D. The one-day difference depends on the month-length rule and rounding. Test tolerance is plus or minus 1 day until the rule is pinned.

**Mahadasha dates.** The listed dates are end dates:

| Mahadasha | Ends | Years | Check |
| --- | --- | --- | --- |
| Jupiter (balance) | 20/5/2009 | 6 y 1 m 20 d remaining | Birth on or about 31/3/2003 (inferred) |
| Saturn | 20/5/2028 | 19 | 2009 + 19 |
| Mercury | 20/5/2045 | 17 | 2028 + 17 |
| Ketu | 20/5/2052 | 7 | 2045 + 7 |
| Venus | 20/5/2072 | 20 | 2052 + 20 |
| Sun | 20/5/2078 | 6 | 2072 + 6 |
| Moon | 20/5/2088 | 10 | 2078 + 10 |
| Mars | 20/5/2095 | 7 | 2088 + 7 |
| Rahu | 20/5/2113 | 18 | 2095 + 18 |

All durations match the standard values and all nine dates fall on 20 May, which indicates the source adds whole calendar years (D-07). 2009 to 2113 is exactly 104 calendar years (16 + 19 + 17 + 7 + 20 + 6 + 10 + 7 + 18 = 120, less the 16 years of Jupiter). The earlier "discrepancy" in v1.0 came from reading these end dates as start dates. It is closed.

### D.3 Panchang test cases

For each date and place, record Tithi, Nakshatra, Yoga and Karana start and end instants from the chosen Drik reference Panchangam (tolerance 1 minute). TC-PAN-01 Tithi change mid-day. TC-PAN-02 Nakshatra change after midnight. TC-PAN-03 Adhika Masa date. TC-PAN-04 Kshaya Tithi. TC-PAN-05 Pradosham and Ekadashi date.

### D.4 Raasi and Nakshatra boundary tests

0.000 (Mesha, Ashwini, Pada 1); 13.333 (Ashwini to Bharani); 29.999 and 30.000 (Mesha to Vrishabha); 359.999 (Meena, Revati, Pada 4); values within 0.01 degrees of each Pada boundary; a value such as 29-59-59.9 that must display as 29-59-59, never 30-00-00.

### D.5 Tolerances

- **Engine versus its ephemeris:** 0.001 degrees.
- **Engine versus independent software:** documented per program, initial target 0.01 degrees, with differences attributed to ayanamsha, node or rounding conventions. Note that the Moon moves about 0.0092 degrees a minute, and the Moon's motion relative to the Sun, which sets Tithi boundaries, is about 0.0085 degrees a minute. A 0.01 degree error is therefore close to 1 minute, so Panchang accuracy depends on the tighter engine tolerance.
- **Nodes:** per the node type chosen.

### D.6 Test profiles to collect

At least 20 reference profiles from trusted Kundli software and printed Panchangams across Tamil Nadu, Karnataka, Andhra Pradesh, Kerala, North India and Sri Lanka, including an unknown-birth-time case, a case near a Nakshatra boundary, and a pre-1950 case to test time-zone history.

## Appendix E. Data Retention Schedule (draft)

| Data | Retention | Basis | Status |
| --- | --- | --- | --- |
| Account data | Until deletion request plus grace period | Service delivery | Grace period D-13 |
| Birth data | Until account or profile deletion | Service delivery | Confirm |
| Calculation runs | 12 months after last use, or with the profile | Minimisation | Decide |
| Payment records and invoices | As tax law requires | Legal obligation | Confirm with accountant |
| Audit logs | Per policy | Security | Decide |
| Support tickets | 2 years after closure | Service quality | Decide |
| Analytics (anonymised) | Per policy | Consent or legitimate use | Confirm with counsel |
| Backups | Rotation window (for example 30 days) | Recovery | Decide |

## Appendix F. API Outline (representative)

**Authentication.** POST /auth/signup, /auth/verify, /auth/login, /auth/logout, /auth/password/forgot, /auth/password/reset, /auth/password/change; GET /auth/sessions; DELETE /auth/sessions/{id}; POST /account/delete-request.

**Profile and places.** GET and PUT /profile; GET /places/search?q=; GET /places/{id}.

**Calculations.** GET /calc/planets, /calc/planets/birth, /calc/raasi-nakshatra, /calc/dasha/vimshottari, /calc/panchang, /calc/charts/d1 (launch); GET /calc/dasha/vimshottari/{mahadasha}/antardasha (paid from launch).

**Content.** GET /prayers, /prayers/{id}, /prayers/{id}/versions/{v}, /search, /recommendations/today.

**User actions.** POST and DELETE /bookmarks; PUT /progress/{prayer\_id}; POST, PUT, DELETE /reminders; POST /feedback/content-suggestion; POST /support/tickets.

**Commerce (launch).** GET /plans; POST /orders; POST /payments/upi/intent; POST /webhooks/payments (signature verified); POST /subscriptions/{id}/cancel; GET /invoices/{id}.

**Admin (role-restricted).** /admin/prayers, /sources, /reviews, /rules, /settings/planetary, /settings/dasha, /users, /subscriptions, /audit, /reports.

## Appendix G. Admin Workflow Example (adding a prayer)

1. Researcher creates a Source record (edition, page, rights).
2. Researcher enters the canonical Sanskrit text twice independently (or diffs two editions) with its exact location (FR-11.9).
3. Text reviewer compares the entry with the source using the checklist.
4. Second reviewer checks (required for Vedic texts).
5. Language reviewer adds transliteration and translations, each approved separately.
6. Tradition advisor links the prayer to recommendation rules (M08) where an authoritative source exists.
7. Authorised editor publishes; the text hash is stored.
8. The audit log records each step.
9. Nightly checks confirm the published hash equals the approved hash.

## Appendix H. Open Decisions

The single register is Section 4 (resolved defaults in 4.1, open decisions in 4.2). D-08 is closed.

## Appendix I. Copy Review Checklist (no predictions)

Reject any system or content text that: states or implies what will happen ("will bring", "will cause", "will improve"); describes a planet as good or bad for the user; promises results from prayer, mantra, puja or remedy; uses fear or urgency ("danger", "must perform now or else"); recommends purchases of ritual items as necessary; or gives medical, financial or legal advice.

**Preferred wording.** Instead of "Saturn will test you": "Saturn is in Makara (Capricorn) from \[date\] to \[date\]." Instead of "Recite this to remove obstacles": "Traditionally recited in \[context\], according to \[source\]." Instead of "Your Mahadasha will bring success": "Jupiter Mahadasha: \[start date\] to \[end date\] (calculated)."

## Appendix J. Research Workstream Cross-Reference

| Module | Research document section |
| --- | --- |
| M03 | Astronomy and Panchangam, G and H; Part 6 item 37 |
| M04 | Astronomy and planetary movements, G; Graha Ganita |
| M05 | Dasha System (item 39) |
| M06 | Nakshatra research, C; Nakshatra System (item 38) |
| M07 | Part 1 and Part 2 chart formats; Varga section |
| M08 | Section 8 (Raasi, Nakshatra and daily prayer recommendation) |
| M09 | Sections 4 and 5 (Mantras, Stotras) |
| M10, M11 | Section 10 (source authenticity, copyright, verification, human review) |
| M12 | Section 9 (language, transliteration, pronunciation) |
| M13 | Section 9 (audio) and Section 10 (recording rights) |
| M17 | Section 6 (Parihara) |
| M18 | Section 3 (Panchangam) and item 36 |
| M19 | Section 7 (daily worship, rituals, festivals and vrata) |
| M21, M22, M25 | Section D (product, business, privacy and data research) |

## Appendix K. Glossary of Development Terms

API: application programming interface. CI/CD: continuous integration and delivery. OTP: one-time password. RTO/RPO: recovery time and recovery point objectives. PCI-DSS: payment card industry data security standard. WCAG: Web Content Accessibility Guidelines. UPI: Unified Payments Interface (India). AutoPay / e-mandate: recurring payment authorisation through bank and gateway. GST: Goods and Services Tax. DPDP Act: Digital Personal Data Protection Act, 2023. PWA: progressive web app. IANA tz: the time zone database used for historical offsets.

## Appendix L. Final Checklist Before Development Starts

- [ ] Tradition advisor appointed; conventions confirmed (D-01, D-02, D-04, D-05, D-22).
- [ ] Ephemeris route chosen: Swiss Ephemeris Professional licence signed, or JPL-based alternative passing the reference tests.
- [ ] Reference profiles collected (D.6) and TC-REF-01 inputs confirmed with the source.
- [ ] TC-DASHA-01 reproduces in the engine (month-length rule pinned).
- [ ] Launch languages and Tamil transliteration decided (D-09).
- [ ] Source records created for the first 50 prayers, rights cleared.
- [ ] Reviewer roster and qualifications recorded.
- [ ] Counsel confirms DPDP obligations and the age and parental-consent approach (D-14); legal review scheduled for M35 pages.
- [ ] Copy review checklist adopted (Appendix I).
- [ ] Technology stack confirmed (Section 3.3).
- [ ] Team roles assigned: product, backend, frontend, data and astronomy, content, QA, design, security.
- [ ] launch gates scheduled: platform billing re-check, gateway, 50 prayers, legal review of terms.

---

End of source appendices.


---

**SRS provenance:** The original SRS was derived from plan v1.2. This revision aligns inherited modules and architecture to plan v1.3 and the approved complete-launch decision. Supplemental requirements remain proposals where the plan is silent; no historical file hash is asserted for this revision.
