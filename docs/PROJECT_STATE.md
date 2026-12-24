# TruckFood — Project State

**Version:** 4.1.0  
**Status:** Active — Discovery / Foundation  
**Last Update:** 2026-12-13  
**Repository:** `AndreVazao/TruckFood`  
**Default Branch:** `main`

## 1. Current Mission

TruckFood is being designed as a platform for professional truck drivers to make better journey decisions.

The core problem is broader than finding restaurants: drivers need opportunities to avoid unsuitable roads and access points, find places where they can stop, park, eat and rest, and then continue their journey.

Core sequence:

**Chegar → Parar → Comer → Descansar → Continuar**

## 2. Product Direction

The initial product direction is a **Truck Intelligence layer** around existing mapping/routing capabilities.

TruckFood should combine:

- driver origin/destination;
- vehicle context;
- mapping/routing provider information;
- known restrictions;
- TruckFood rules;
- trusted locations and services;
- community observations;
- confidence and freshness of information.

TruckFood is not initially intended to replace mature navigation engines.

## 3. Discovery Documentation Completed

The discovery baseline now includes:

- `docs/VISION.md`
- `docs/REQUIREMENTS.md`
- `docs/USER_PERSONAS.md`
- `docs/USER_JOURNEYS.md`
- `docs/VEHICLE_PROFILE.md`
- `docs/LOCATION_MODEL.md`
- `docs/RESTRICTIONS_AND_TRUST.md`
- `docs/DATA_STRATEGY.md`
- `docs/MVP.md`
- `docs/ROADMAP.md`
- `docs/PROVIDER_RESEARCH.md`
- `docs/LICENSING.md`
- `docs/SOURCE_REGISTRY.md`
- `docs/DISCOVERY_FINDINGS.md`
- `docs/PORTUGAL_DATA_SOURCES.md`
- `docs/PROVIDER_COSTS.md`
- `docs/VEHICLE_PROFILE_ADR-0003.md`
- `docs/adr/ADR-0001-product-direction.md`
- `docs/adr/ADR-0002-provider-abstraction.md`
- `docs/adr/ADR-0004-location-poi-domain-model.md`
- `docs/adr/ADR-0005-initial-domain-persistence-model.md`
- `docs/adr/ADR-0006-provenance-trust-confidence-model.md`
- `docs/adr/ADR-0007-restriction-effective-time-model.md`
- `docs/adr/ADR-0008-system-architecture-module-boundaries.md`
- `docs/adr/ADR-0009-api-boundaries-error-contracts.md`
- `docs/adr/ADR-0010-offline-map-packages-vehicle-modes.md`
- `docs/adr/ADR-0011-security-privacy-authorization-rls.md`
- `docs/adr/ADR-0012-geospatial-storage-query-strategy.md`
- `docs/adr/ADR-0013-provider-adapter-contracts-capability-model.md`
- `docs/adr/ADR-0014-mvp-api-cross-platform-vehicle-experience.md`
- `docs/adr/ADR-0015-fleet-organizations-driver-groups-live-location.md`
- `docs/adr/ADR-0016-organization-membership-fleet-assignments.md`
- `docs/adr/ADR-0017-authorization-model-permission-matrix.md`
- `docs/adr/ADR-0018-database-logical-physical-model.md`
- `docs/specifications/DATABASE_SCHEMA_V1.md`
- `docs/specifications/API_CONTRACT_V1.md`
- `docs/specifications/openapi-v1.yaml`
- `docs/specifications/PROVIDER_CONTRACTS_V1.md`
- `docs/specifications/provider-contract-v1.schema.json`
- `docs/specifications/examples/provider-capability.fixture.json`
- `docs/specifications/examples/provider-result.fixture.json`
- `docs/specifications/PROVIDER_RUNTIME_V1.md
- `docs/specifications/PROVIDER_QUOTA_RECONCILIATION_V1.md``
- `src/truckfood_providers/__init__.py`
- `src/truckfood_providers/registry.py`
- `tests/test_provider_registry.py`
- `docs/specifications/PROVIDER_REGISTRY_V1.md`
- `docs/specifications/provider-registry-v1.schema.json`
- `docs/specifications/examples/registry.fixture.json`
- `docs/adr/ADR-0019-provider-registry-deterministic-selection.md`
- `.github/workflows/openapi-contract-validation.yml`

### 5.19 Provider registry and deterministic selection

ADR-0019 and the Provider Registry v1 specification define a registry manifest that references a separately versioned capability declaration by immutable reference and SHA-256 digest. Registry metadata covers adapter identity/version, environment, lifecycle, rights-review governance, operational health and configuration key names only; capability details remain authoritative in the declaration. Selection is eligibility-first and deterministic, with fail-closed handling for unknown/expired rights and unknown safety-critical vehicle support. No silent downgrade from truck routing to car routing is permitted. A synthetic fixture, JSON Schema and independent CI validation step have been added. This is documentation and structural validation only: there is no runtime registry, selector, health probe, live adapter or approved production provider.

### 5.20 Initial provider registry runtime (feature branch)

The feature branch `feat/provider-runtime-v1` introduces the first executable provider-runtime slice in `src/truckfood_providers`. It loads registry manifests, confines capability declaration paths to an explicit repository root, verifies SHA-256 pins and provider/adapter version identity, then applies deterministic eligibility-first selection. The selector fails closed on non-enabled lifecycle/environment, unapproved or overdue rights review, unknown/stale/unavailable health, unsupported operation/family/geography, missing required vehicle parameters and data rights not explicitly allowed. Eligible candidates are ordered by ascending priority and stable registry ID. It performs no network calls, dynamic imports, secret retrieval or adapter invocation.

Fifteen standard-library unit tests cover selection, digest/path/identity integrity, rights, vehicle capability, geography, health, lifecycle, environment, no-fallback behaviour and deterministic ordering. The CI workflow now runs these tests after schema validation. The sample registry fixture remains intentionally ineligible and synthetic.

This is an initial runtime foundation, not a production provider platform. Full runtime JSON Schema validation, regional geometry, conditional-rights evaluation, configurable health thresholds, quota/cost enforcement, trusted adapter registration/invocation and real provider integration remain outstanding. The branch requires a successful GitHub Actions run and review before merge. No provider is approved for production.

## 4. Repository Foundation

Confirmed foundation documents include:

- `README.md`
- `LICENSE`
- `PROJECT_CONSTITUTION.md`
- `PRODUCT_MANIFESTO.md`
- `docs/PROJECT_STATE.md`
- `docs/PRINCIPLES.md`
- `docs/HISTORY.md`

## 5. Product Decisions Now Established

### 5.1 Primary user

The professional truck driver is the highest-priority persona.

### 5.2 Central geographic entity

The central entity is **Location / POI**, not Restaurant.

ADR-0004 formalises Location as the stable TruckFood geographic entity. A Location can expose multiple capabilities/services such as parking, food, fuel, showers, toilets, accommodation, workshop or other driver services.

### 5.3 Vehicle context

Vehicle characteristics are a first-class concern because physical and access suitability depends on the vehicle.

ADR-0003 defines the minimum viable vehicle context: dimensions, gross weight, axle context, configuration, conditional ADR attributes and selected operational attributes.

### 5.4 Location suitability

Location existence, location capability and vehicle suitability are separate concepts. A restaurant may exist and offer parking while still being unsuitable for a particular truck because of access, dimensions, restrictions or temporal conditions.

### 5.5 Trust

Critical information must preserve provenance, freshness and confidence. Official, provider, community and inferred information must remain distinguishable.

### 5.6 Safety boundary

The absence of a known restriction must never be interpreted as proof that no restriction exists.

TruckFood must not claim universally safe or legally compliant truck routing until data quality, coverage, licensing and validation justify that capability.

### 5.7 MVP boundary

The MVP focuses on useful discovery of locations, truck-relevant parking, food, community information and basic driver/vehicle context, while preparing the architecture for future restriction intelligence.

### 5.8 Provider abstraction

External maps, routing, geocoding, restriction and POI services will be isolated behind provider adapters. Provider-specific objects must not become the TruckFood domain model.

### 5.9 Domain / persistence boundary

ADR-0005 establishes the first canonical domain model before database implementation.

The model separates:

- identity and user context;
- vehicle and journey context;
- Location and capabilities/services;
- access rules, restrictions and suitability assessments;
- observations, reviews, provenance and external references;
- provider snapshots outside the canonical domain.

TruckFood-owned canonical IDs are used for core entities. External provider IDs remain references and must not become primary identity.

Time-varying facts must preserve their relevant observation, receipt, validation and effective periods rather than silently rewriting historical evidence.

The initial model is deliberately implementation-neutral: exact SQL tables, PostGIS strategy, indexes, RLS, API contracts and provider schemas remain follow-up decisions.

### 5.10 Architecture direction

ADR-0008 proposes a modular monolith with explicit Presentation, Application, Domain, Persistence, Integration/Provider Adapter and optional Background Work boundaries. Domain logic remains independent of UI frameworks, Supabase SDKs and vendor-specific types. The first implementation should avoid microservices and unnecessary infrastructure. Security/RLS, spatial storage and provider contracts remain separate decisions.

### 5.11 API boundary direction

ADR-0009 proposes use-case-oriented, TruckFood-owned API contracts. The API must validate input, authorize protected operations, return stable response shapes, and distinguish empty results from partial results, provider failures, unknown data, conflicts and stale evidence. Exact endpoints, transport details, error codes, versioning and rate limits remain open.

### 5.12 Offline maps and vehicle modes

ADR-0010 records the product direction for user-managed offline area packages and an explicit travel-mode choice: car, truck or special/oversized load. Offline capabilities must be separated into map viewing, saved-place search, known restrictions, local route calculation and truck-aware evaluation. Each package must show coverage, data families, source attribution and last update. Lack of connectivity means no live traffic or guaranteed awareness of new/temporary restrictions. Full offline truck routing remains conditional on provider licensing, local data quality and validation.

### 5.13 Security, privacy and authorization

ADR-0011 proposes a least-privilege, deny-by-default model across APIs, persistence, community content, administration and offline storage. Public location discovery must expose only intentionally public fields; private profiles, vehicle data and journeys must be owner-scoped. User submissions remain untrusted until appropriately reviewed. If Supabase is selected, RLS must be designed per operation and tested against anonymous access, cross-user access, ownership changes and privilege escalation. Privileged secrets must remain server-side. Offline caches and sync must respect account boundaries and must not trust cached permissions. These are documented requirements, not yet implemented security controls.

### 5.14 Geospatial storage and queries

ADR-0012 proposes PostgreSQL/PostGIS as the preferred spatial persistence direction, conditional on confirming managed-hosting support, version, cost, backup/restore and deployment constraints. EPSG:4326 is the canonical interchange reference, with explicit longitude/latitude ordering and preservation of source precision/uncertainty. Location sites, entrances, parking/service areas, roads, restrictions and coverage regions require distinct spatial representations; a site pin is not a truck entrance. Nearby, corridor, restriction-intersection, viewport and coverage queries are required progressively. Spatial proximity does not establish vehicle access or safety. Geometry storage, provider licensing, ODbL obligations, RLS and offline package rights must be validated before migrations. PostGIS is a proposed direction, not an enabled extension or implemented feature.

### 5.15 Provider adapters and capability contracts

ADR-0013 proposes TruckFood-owned provider ports and adapters for map display, geocoding, routing, restriction/data, POI/business and TruckFood-owned data. Application/domain contracts must not expose vendor SDK types or identifiers as canonical entities. Each adapter must declare supported operations, geographic coverage, actual vehicle parameters, time-dependent support, output/freshness limitations, quotas, costs, attribution and separate rights for display, transient processing, caching, persistent storage, transformation, redistribution and offline use. Unsupported, empty, partial, stale, rate-limited and unavailable outcomes must remain distinguishable. Fallback is permitted only when the alternative meets the required capability and rights; a generic car route must never silently replace a required truck route. Deterministic fixture-based contract tests must work without paid credentials. These are architecture requirements; no provider adapter or live integration is claimed implemented.

### 5.16 Cross-platform experience and vehicle selection

ADR-0014 establishes responsive Android phone, Android tablet and PC/web experiences using shared domain and API contracts. The design must adapt to different Android versions, manufacturers, screen sizes, memory/performance levels, input methods and connectivity; exact minimum OS/browser support must be evidence-based and tested before being promised. Vehicle selection is a critical journey input, not a generic mode toggle: drivers may maintain multiple profiles (for example Jeep/4x4, van, rigid truck, tractor with semi-trailer, multi-trailer combination and special/oversized load) and explicitly select the correct profile per journey. Profiles must represent complete vehicle/combination dimensions, gross mass, axle configuration and loads, trailers, applicable ADR attributes and permit context. Unknown, missing, unconfirmed and not-applicable values remain distinct; missing safety-critical values must never be replaced by defaults. Vehicle-sensitive evaluations must disclose which attributes were actually applied and preserve the profile version/snapshot used for historical journeys. These are design requirements, not implemented compatibility or vehicle-evaluation features.

### 5.17 Future fleet management and driver-phone live location

ADR-0015 prepares a future B2B multi-tenant fleet capability: business organizations, subscription entitlements, fleet groups, role-scoped administrators/dispatchers, driver memberships, assignments, company fleet vehicles and a PC/web management dashboard. Drivers may use the ordinary TruckFood app on their own Android phones to share phone GPS during an explicitly disclosed, purpose-bound and time-limited work/assignment session, subject to approved privacy/legal policy. The dashboard must identify this source as driver-phone location, show last-update/freshness/accuracy and distinguish it from genuine vehicle-mounted tracker telemetry. Phone position is not proof that the truck is physically at that point, nor that the driver is with or away from the vehicle. No automated accusation, discipline or abandonment conclusion may be based on proximity, stale coordinates, missing updates or permission/device failures. Tenant, group, assignment and role isolation, visible session controls, off-duty cessation, revocable device sessions, minimal retention, audit trails and GDPR/employment-law review are release gates. The capability is future architecture only: no subscriptions, GPS tracking, background service or fleet dashboard is implemented.

### 5.18 Organization, membership, groups, fleet assets and assignments

ADR-0016 proposes a complete multi-tenant fleet domain. User Account and personal Driver Profile remain independent of organizations; one user may hold explicit memberships in multiple organizations. Organization Membership, invitation, scoped role grants, group membership and operational Assignment are distinct relationships with separate lifecycles. Groups belong to one tenant and cannot grant access without active organization membership. Candidate roles are owner, fleet_admin, dispatcher, safety_manager, driver and viewer, but a final server-enforced permission matrix remains open.

ADR-0016 also separates a reusable, versioned technical Vehicle Profile from an organization-owned Fleet Vehicle asset and from a time-bounded driver/vehicle/group/task Assignment. Assignment overlap/exclusivity is policy-driven rather than assumed universally; history is auditable and journey records preserve the exact profile snapshot used. Subscription, Plan, Entitlement and Usage are separate from authorization: payment status alone does not grant resource access. Offboarding and organization closure revoke access and active sharing, preserve required history and do not delete a user's personal account. Location sharing remains purpose-bound, visible, time-limited and assignment-aware under ADR-0015. This is proposed domain architecture only; none of these fleet capabilities are implemented.

### 5.19 Authorization model and permission matrix

ADR-0017 proposes a permission-based, deny-by-default authorization model that extends ADR-0011 and ADR-0016. It defines stable permission namespaces for organization administration, memberships, groups, fleet vehicles, vehicle profiles, assignments, location sessions/history, compliance, audit and subscription entitlements. Authorization combines authenticated subject, active organization membership, explicit permission, resource scope (self, assigned, group, organization, public or exceptional platform), resource lifecycle and contextual conditions. Roles are permission bundles, not trusted client claims.

A conservative initial role matrix is documented for owner, fleet_admin, dispatcher, safety_manager, driver and viewer. It deliberately denies ordinary access to historical location by default; live location requires a valid, visible, purpose-bound session and matching scope. Sensitive fields, reads, exports and support access require minimization and audit. Revocation, offline caches, background jobs, object storage, webhooks and exports must observe the same tenant boundaries. ADR-0017 also defines a 20-case minimum security test matrix and implementation gates. The matrix remains proposed pending product and privacy/legal review; no RLS, authorization guard, audit pipeline or security test is claimed implemented.


### 5.20 Logical and physical database model

ADR-0018 translates the established domain into proposed relational table families for identity/personal driver context, organizations/memberships/groups, vehicle profiles and immutable versions, fleet assets/assignments, journeys/routes/snapshots, locations/services/entrances/access, restrictions and temporal applicability, evidence/provenance/community, location-sharing sessions/telemetry, plans/entitlements/usage and audit/operational records. It defines canonical UUID identity, tenant-aware composite foreign keys, temporal conventions, candidate constraints/indexes, retention/deletion principles, migration sequencing and validation gates.

The design prefers PostgreSQL with PostGIS conditional on hosting/version/cost, licensing, backup/restore and query validation. It explicitly separates technical vehicle profiles from fleet assets and historical journey snapshots; separates location capability from access and suitability; and requires tenant isolation across indirect child records. Sensitive phone-location samples require a valid visible purpose-bound session and restricted retention/access. These are proposed database decisions only: no SQL schema, migration, Supabase configuration, PostGIS extension, RLS policy, trigger or persistence implementation has been applied.


### 5.21 First database schema specification

`docs/specifications/DATABASE_SCHEMA_V1.md` narrows ADR-0018 into a proposed first-release persistence contract. It specifies candidate columns, types, constraints and indexes for user profiles, personal vehicle profiles and immutable versions, location/service/capability records, geometry/provenance, external references, observations, optional reviews and optional journey snapshots. It distinguishes included foundations from deferred fleet, subscription, live-location, full restriction-engine and offline-package domains.

The specification defines metric canonical units, UTC timestamps, explicit unknown/not-applicable semantics, immutable vehicle versions and journey snapshots, public/private data boundaries, owner isolation and migration gates. Reviews and journey history remain explicit scope decisions; PostGIS and Supabase remain conditional. It is a specification only: no SQL, migration, database instance, RLS policy, seed data or application persistence has been created or deployed.


### 5.22 API contract v1

`docs/specifications/API_CONTRACT_V1.md` defines the proposed TruckFood-owned HTTP API v1 shared by Android phone/tablet and PC/web clients. It establishes versioning, authentication context, common response/error envelopes, stable error codes, pagination, idempotency, concurrency, endpoint catalogue, representative payloads, domain states, validation/security/observability requirements and a 25-case minimum contract test suite.

The proposed MVP surface covers current-user profile, personal vehicle profiles and immutable versions, published location/service discovery, community observations and optional reviews/journey history. Fleet, subscription and live-location namespaces are explicitly deferred. Provider failures, partial results, stale/conflicting evidence and unknown vehicle/access attributes remain distinguishable. This is a contract specification only: no routes, controllers, OpenAPI file, middleware, database queries, provider adapters or deployed service have been implemented.

### 5.23 OpenAPI 3.1 contract specification

`docs/specifications/openapi-v1.yaml` translates the proposed API contract into an OpenAPI 3.1 document. It describes the initial system, driver, personal vehicle-profile/version, published location/service/evidence-summary, community observation/report and conditional review/journey operations; bearer authentication; shared success/error envelopes; pagination, idempotency and concurrency headers; and reusable domain schemas.

The specification intentionally excludes future organization/fleet routes. Review and journey operations are marked conditional and must be enabled only if approved for the release. The illustrative server URL uses the reserved `.invalid` domain and is not a deployment endpoint. The YAML has been committed and re-fetched from GitHub to verify its stored contents, but has not yet been run through an OpenAPI parser/linter or contract-test suite. It remains a documentation artifact: no API implementation, route, middleware, database or deployment exists.

### 5.24 Provider contract v1 and automated validation gate

`docs/specifications/PROVIDER_CONTRACTS_V1.md` defines two TruckFood-owned provider records: versioned capability declarations and normalized operation results. The machine-readable `provider-contract-v1.schema.json` (JSON Schema Draft 2020-12) captures capability families, operation support, geographic coverage, vehicle-parameter support, freshness, separate data-use rights, attribution, cost/reliability metadata, provenance, normalized outcomes and stable provider error categories.

Two deterministic fixture records are included under `docs/specifications/examples/`. They are explicitly synthetic and do not claim real provider coverage, licensing approval or live integration. The contract preserves the distinction between empty, partial, unsupported, unavailable, rate-limited and invalid responses. Unknown capability or data rights must fail closed for safety-sensitive and persistence/offline decisions.

`.github/workflows/openapi-contract-validation.yml` adds a GitHub Actions validation gate: Redocly CLI (pinned) lints the OpenAPI 3.1 document, and Python 3.12 with a pinned JSON Schema validator checks the provider schema and all fixture files. The workflow is configured for relevant pushes, pull requests and manual dispatch. CI run #9 passed OpenAPI lint, provider/registry schema and fixture validation, and 18 provider-registry runtime tests on commit 73caab9. This validates specifications and registry runtime only; it does not call live providers.

## 6. Discovery Research Findings

Current web research confirms:

- OpenStreetMap contains useful truck-related restriction structures including height, physical height, width, physical width, length, weight, axle load, HGV access, hazardous-material access and conditional restrictions.
- HERE Routing supports truck routing with vehicle parameters and considers legal, physical, hazardous-material and time-dependent restrictions.
- HERE also documents regional differences in truck restriction coverage, confirming that coverage itself must be part of TruckFood's trust model.
- TomTom also exposes truck vehicle types and vehicle dimensions/restrictions in its routing SDK.
- OpenStreetMap is licensed under ODbL and requires attribution; share-alike implications must be handled deliberately when distributing OSM-derived databases.

### Portugal-specific findings

- IMT is a primary regulatory source for dangerous-goods restrictions and ADR material.
- Infraestruturas de Portugal is a primary candidate for national-road operational information and time-dependent traffic regimes.
- A current 2026 example shows why temporal rules matter: restrictions for heavy goods vehicles on Porto's VCI enter into force on 15 September 2026.
- Portuguese road-network legislation explicitly recognises service areas, rest areas and parking areas.
- Road concessionaires publish useful service-area details, including heavy-vehicle parking and driver facilities at some locations.
- There is no single identified Portuguese nationwide feed that is sufficient for TruckFood's complete parking/food/service database.
- Portugal is therefore a viable first market, but requires a multi-source strategy with explicit provenance and validation.

### Provider-cost findings

- Google Maps Platform uses SKU-based pay-as-you-go pricing; public list prices include free monthly usage for several Routes, Geocoding and Places SKUs, after which usage is charged per 1,000 events.
- Mapbox offers free tiers and usage-based pricing for Directions, Search and Geocoding, with different licensing/data-use implications for temporary versus permanent geocoding.
- HERE and TomTom remain technically strong truck-routing candidates, but exact production cost and contractual terms must be evaluated against the intended commercial plan and volume.
- Cost must be evaluated as total operating cost, not only API request price.

### Vehicle-model findings

Portuguese legislation defines and regulates dimensions, gross weight and axle-weight concepts separately. The research therefore confirms that TruckFood cannot safely reduce the vehicle profile to a single generic "truck size" value.

ADR is treated as a conditional vehicle/journey capability rather than a mandatory field for every driver.

### Location-model findings

- A real-world truck-relevant place commonly combines several services; therefore Location must not be a single-category POI enum.
- Location capabilities should be represented independently from access/suitability.
- Access may differ by vehicle, entrance, service and time.
- Parent locations may contain child service records when service-level precision is required.
- Provider identifiers remain references to a TruckFood-owned Location identity.
- Community observations are evidence with timestamps and confidence, not automatic authoritative truth.
- Suitability should support `suitable`, `suitable_with_conditions`, `unsuitable_known`, `unknown`, `temporarily_unavailable` and `insufficient_data` rather than forcing a binary answer.
- OpenStreetMap tagging guidance supports representing restaurants, fuel stations and related facilities separately and includes fields such as opening hours, HGV access and maximum height, reinforcing the separation between Location, capability and access.

## 7. Provider Strategy

Conceptual provider boundaries:

1. Map Provider
2. Geocoding Provider
3. Routing Provider
4. Restriction/Data Provider
5. POI/Business Provider
6. TruckFood-owned/community data

The project must compare Portugal and European coverage, cost, quotas, licensing, caching/storage rights, data quality and failure behaviour before freezing a provider.

## 8. Product Domains Under Consideration

- Identity
- Vehicle
- Journey / Routing
- Restrictions
- Locations / POIs
- Parking
- Food / Restaurants
- Rest
- Community
- Reviews
- Photos
- Search
- Notifications
- Analytics
- Administration
- Trust / Data Provenance

## 9. Critical Product Risks

1. Incorrect or stale road restriction information.
2. Presenting inferred route suitability as guaranteed safety.
3. Insufficient coverage of truck parking and services.
4. Licensing restrictions around map, traffic and road data.
5. Vendor lock-in.
6. Uncontrolled scope expansion.
7. Building UI before the data and domain model are stable.
8. Designing a vehicle model that is either too weak for real-world use or unnecessarily complex for the MVP.
9. Assuming that technically accessible external data is commercially reusable.
10. Treating provider coverage as universal when it is not.
11. Allowing provider request volume to become an uncontrolled operating cost.
12. Treating gross weight as a substitute for axle-specific restrictions.
13. Entity duplication/conflicts when multiple providers describe the same physical location.
14. Allowing time-varying facts to overwrite historical evidence without preserving their provenance and effective period.

## 10. Architecture Governance

The project will use:

- Architecture Decision Records (`docs/adr/`)
- Request for Comments (`docs/rfc/`)
- Domain specifications (`docs/specifications/`)
- Versioned diagrams (`docs/diagrams/`)
- This project-state document as the operational memory of the repository.

## 11. Current Phase

### Phase -1 — Discovery & Product Foundation

**Status:** In progress.

The product, provider/data, vehicle-model, Location/POI, persistence, provenance/trust, restriction/time, proposed system architecture, API boundaries, offline/vehicle-mode direction, security/privacy direction, preferred geospatial storage/query direction, provider adapter/capability contracts, cross-platform/vehicle-selection requirements, future fleet organization/membership/group/asset/assignment domain and proposed authorization permission matrix are documented. ADR-0008 proposes a modular-monolith direction, ADR-0009 records API contract principles, ADR-0010 records staged offline package and vehicle-mode requirements, ADR-0011 proposes least-privilege authorization and RLS requirements, ADR-0012 proposes PostgreSQL/PostGIS subject to hosting/licensing/query validation, ADR-0013 defines TruckFood-owned provider contracts and capability declarations, and ADR-0014 defines cross-platform experience and explicit multi-profile vehicle selection. Physical spatial schema, concrete provider selection, exact client support matrix, fleet privacy/legal policy, tenancy implementation and live integrations remain open before implementation.

The next work is to obtain a successful automated specification-validation run, resolve any lint/schema findings, then continue architecture/API/security and deeper commercial/licensing validation; provider integrations and application coding remain gated.

## 12. Immediate Next Steps

1. Obtain and review a successful run of `.github/workflows/openapi-contract-validation.yml`; fix all OpenAPI lint and provider-fixture/schema findings.
2. Review ADR-0016 and ADR-0017 together; approve the organization domain, role/permission matrix, scope rules and open questions before physical schema design.
3. Specify privacy-reviewed location-sharing session lifecycle, driver notice, permissions, off-duty cessation, retention and audit requirements.
4. Define fleet dashboard API scopes and source/freshness semantics for driver-phone GPS versus vehicle tracker telemetry.
5. Validate Portuguese/EU employment privacy obligations, lawful basis, controller/processor roles and any required impact assessment before any fleet pilot.
6. Define the provider registry/configuration lifecycle, review/expiry policy and capability declaration storage format based on `PROVIDER_CONTRACTS_V1.md`.
7. Specify MVP API request/response schemas, authorization matrix and error catalog.
8. Define client technology options and a realistic Android/OEM/screen/performance and PC/browser support matrix using target-user/device evidence.
9. Prototype responsive UX and vehicle-profile selection flows for phone, tablet and PC.
10. Refine the vehicle model for full combinations, multiple trailers, axle-group loads, load dimensions and jurisdiction-specific permits/ADR attributes.
11. Define vehicle-profile completeness rules, active journey selection and immutable historical profile snapshots.
12. Define cross-platform client capability negotiation, local database migrations and offline package compatibility.
13. Validate PostgreSQL/PostGIS availability, version, hosting cost, backup/restore and local-development parity.
14. Prototype nearby, route-corridor and restriction-intersection queries using representative Portugal-first sample data; compare geometry/geography choices and query plans.
15. Define the physical Location, entrance, service-area and restriction geometry relationships, including precision/quality metadata.
16. Build fake/in-memory provider adapters and deterministic conformance tests before live integrations.
17. Validate the proposed security model against the eventual schema; define RLS policies and executable security tests if Supabase is selected.
18. Evaluate offline-capable map/routing options and licensing, including source-specific caching and redistribution rights.
19. Define measurable Portugal-first geographic and truck-parameter coverage requirements.
20. Define an MVP migration and rollout plan.
21. Define freshness/review policies by data family.
22. Validate Portuguese official and concessionaire data sources in more depth.
23. Research European expansion and cross-border restriction sources.
24. Obtain/compare current commercial pricing and contractual terms for HERE and TomTom truck routing.
25. Compare OSM infrastructure/hosting approaches with commercial map hosting.
26. Define an initial operating-cost budget, quotas and request limits.
27. Validate the architecture/domain model against real driver journeys, parking and access cases.
28. Review privacy notice, retention, export/deletion, secret rotation and incident-response requirements.
29. Review and approve the first-release table scope in `docs/specifications/DATABASE_SCHEMA_V1.md`, especially journeys, reviews and full vehicle-combination support.
30. Review and freeze the API endpoint scope, error catalog, auth requirements and domain enums in `docs/specifications/API_CONTRACT_V1.md`.
31. Validate `docs/specifications/openapi-v1.yaml` with an OpenAPI 3.1 parser/linter; reconcile any schema or semantic differences against `API_CONTRACT_V1.md`.
32. Expand the contract CI gate with deterministic OpenAPI/API semantic tests after the initial linter and JSON Schema validation pass, without activating paid services.
33. Validate identity UUID mapping, PostgreSQL/PostGIS hosting, measurement semantics, geometry/SRID and source licensing.
34. Produce reviewed SQL migrations with rollback/recovery notes only after those gates pass.
35. Run clean-database, integrity, owner-isolation, anonymous-public-read and privilege-escalation tests before non-production deployment.
36. Only then freeze the first database migration and begin implementation.

## 13. North Star Direction

The long-term product metric should focus on useful, trusted journey information rather than downloads alone.

Candidate North Star:

**Number of active, trusted locations and journey facts that are useful to professional drivers.**

The exact metric will be validated during product discovery.

## 14. Historical Decision

TruckFood has explicitly evolved from the original restaurant-discovery concept into a broader professional-driver journey platform. Restaurant discovery remains important, but the central problem is helping trucks **arrive, stop, eat, rest and continue** with better information.

This change must remain visible in future architecture and product decisions.


### 5.25 Provider registry runtime v1 — CI verified

The provider registry runtime is implemented on branch feat/provider-runtime-v1 and proposed in PR #1. It loads the registry manifest, verifies repository-contained capability declaration paths and SHA-256 pins, checks identity/version consistency, and selects candidates deterministically only when environment, lifecycle, rights review, health, operation, geography, vehicle parameters and exact rights are eligible. It does not dynamically import adapters or call networks. CI run #9 passed OpenAPI lint, provider/registry schema and fixture validation, and 18 registry runtime tests on commit 73caab9. PR #1 remains open and unmerged.

### 5.26 Trusted provider adapter dispatch v1 — proposed in PR #2

Branch feat/provider-adapter-dispatch-v1 adds an explicit in-process adapter allowlist and normalized dispatch boundary in src/truckfood_providers/adapters.py. Application code registers concrete adapter instances by exact adapter_id and adapter_version; registry manifest data cannot load code. Dispatch requires a successful registry selection, a declared supported operation and a matching registered adapter/version. Unknown adapters, unsupported operations, invalid adapter results and exceptions fail closed with normalized outcomes. The package exports the new API, and tests cover registration, dispatch, mismatch, exception normalization and result validation.

This is a stacked change based on PR #1 and is not yet merged. It intentionally does not implement live providers, dynamic imports, credentials, timeouts, retries, failover, circuit breakers, quotas, billing or telemetry. The retryable field is informational only; no retry is performed. CI run #11 passed on the preceding PR head; the latest test refinement separately verifies that a provider-declared operation absent from the registered adapter is rejected before invocation. CI run #13 passed on the latest PR #2 head a8d9831943ae03936c74b3b1a135fba6d692be7f: OpenAPI lint, provider/registry schema and fixture validation, and the complete provider-registry runtime test suite all succeeded. Run #12 was cancelled before validation steps completed; it was superseded by successful run #13. PR #2 remains open and unmerged.


### 5.27 Provider resilience policy v1 — design gate (PR #3)

Branch `feat/provider-resilience-policy-v1` is stacked on PR #2 and introduces a proposed resilience policy specification and ADR-0020. This increment defines bounded, operation-aware retries, adapter-enforced deadlines, circuit-breaker states, centrally enforceable quota/budget accounting, and strictly capability-preserving failover. It is a design/documentation gate only: no retry, timeout enforcement, circuit breaker, quota ledger, billing, telemetry or failover runtime is claimed as implemented. Runtime work must follow with deterministic tests and explicit limits; in-memory counters alone are not production quota enforcement. PR #3 must remain open for review, with PR #1 and #2 also unmerged.


### 5.28 Provider retry engine v1 — implementation proposal (PR #4)

Branch `feat/provider-retry-engine-v1` is stacked on PR #3. It adds `ResilienceExecutor` and `RetryPolicy` with a maximum of three total attempts, retries restricted to explicitly retryable transient `unavailable`/`rate_limited` outcomes, full-jitter exponential backoff, a cooperative total execution budget, injected clock/sleeper/random sources, safe retry metadata and deterministic unit tests.

Important limitation: the current adapter interface is synchronous. The executor cannot forcibly interrupt a blocked adapter call. It rejects late results after the call returns and clips retries/sleeps to the remaining budget; each future network adapter must enforce connect/read/total timeouts in its transport client. This is not a production hard-cancellation guarantee. At the time of this PR #4 baseline, operation-level idempotency was not yet modeled. PR #5 adds an explicit per-operation retry-safety contract; until that contract is adopted by a caller, the safe default remains no retry.

The new implementation is a stacked PR proposal only. No circuit breaker, persistent/shared quota ledger, billing, failover, live provider or paid API call is included. PRs #1–#3 remain open and unmerged pending review.

CI run #15 (GitHub Actions, 2026-11-15) failed in the provider runtime test step before executing any test body: `src/truckfood_providers/__init__.py` contained literal escaped newline sequences (`\\n`) in Python source, producing a SyntaxError during test-module imports. OpenAPI lint and provider/registry schema+fixture validation passed; the runtime test suite did not run successfully. A corrective commit rewrites package exports with real line breaks. The pre-attempt deadline test was also corrected to use a deterministic clock sequence (start at 0, next deadline check at 2 with a 1-second budget), so it now exercises an actually expired deadline. These fixes are committed to the PR #4 branch; a fresh CI run is required before claiming validation success.



### 5.29 Provider operation idempotency v1 — implementation proposal (PR #5)

Branch `feat/provider-operation-idempotency-v1` is stacked on the verified PR #4 head. It adds `RetrySafety` with three explicit modes: `never` (default), `idempotent`, and `idempotency_key_required`. The retry executor now receives an immutable `ExecutionContext` on every attempt. For key-required operations, configuration is rejected before the callback runs unless a non-empty key is supplied, and the same key is passed unchanged on every attempt. Adapter retry flags cannot override the operation-level `never` policy.

Deterministic tests cover default-deny retry behavior, allowlisted retries for declared idempotent operations, required-key validation, stable key propagation across attempts, conflict/invalid no-retry behavior, deadlines and sanitization. The new specification explicitly warns that the executor cannot prove a callback forwards the key or that a provider honours deduplication. Reservations, orders and payments must remain `never` until provider-specific idempotency semantics are verified. No live integration, payment, booking or network call is enabled.

PR #5 is a proposal only, stacked on PR #4. It must pass the full GitHub Actions contract/runtime workflow and review before merge. PRs #1–#5 remain open and unmerged.


### 5.30 Provider circuit breaker v1 — implementation proposal (PR #6)

Branch `feat/provider-circuit-breaker-v1` is stacked on the CI-verified PR #5 head. It adds a thread-safe, process-local circuit breaker isolated by exact provider identity and operation. The configurable default opens after three consecutive `unavailable` outcomes, waits 30 seconds, and permits one concurrent half-open probe. Open circuits reject calls locally with a normalized unavailable result and retry-after metadata. Successful half-open probes close the circuit; unavailable probes reopen it. Invalid, unsupported, conflict and rate-limited outcomes do not count as provider-health failures.

Deterministic tests cover closed/open/half-open transitions, provider/operation isolation, no invocation while open, probe concurrency, failure reset, stale in-flight completion protection and bounded state capacity. The in-memory state map is capped at 1,024 entries by default; only least-recently-used closed entries may be evicted, while open/half-open entries are preserved. If capacity is exhausted by active entries, new calls fail closed without invoking the provider. This implementation is process-local only: it is not shared across workers or restarts and is not a production distributed breaker. It does not select alternatives, implement failover, quotas, billing, persistence or live provider calls.

PR #6 is stacked on PR #5. Its full GitHub Actions workflow passed on 2026-11-19 (run #44379865079); it remains unmerged pending review. PRs #1–#6 remain open and unmerged.


### 5.31 Provider quota manager v1 — implementation proposal (PR #7)

Branch `feat/provider-quota-manager-v1` is stacked on the CI-verified PR #6 head. It introduces explicit quota policies per exact provider/operation pair, atomic process-local reservations, settlement using actual units, release, TTL expiry, stable caller-supplied reservation IDs, bounded reservation records and fail-closed behavior when policy or capacity is missing. Outstanding reservations count against the limit before the provider callback may be invoked.

The unit is a provider-neutral cost unit, not an assumed currency or universal request price. The caller must reserve before dispatch and settle or release afterwards. Uncertain provider outcomes must not automatically release quota because billable work may already have occurred. Reservation IDs are not provider idempotency keys. Deterministic tests cover concurrency, limit enforcement, settlement, release, expiry, idempotent active reservation, replay protection, window reset, policy isolation and fail-closed capacity.

Important production boundary: this v1 ledger is process-local and in-memory. Multiple workers and restarts have independent counters; it is not production multi-worker quota enforcement. Production requires a shared transactional/atomic backend and durable reconciliation, which are intentionally outside this increment. No credentials, paid calls, billing, purchases, live provider integrations or deployment changes are included.

PR #7 is stacked on PR #6. Its full GitHub Actions workflow passed on 2026-11-19 (run #44605877646; 74 runtime tests); it remains open and unmerged pending review. PR #8 adds a corrective follow-up for reservation expiry safety. PRs #1–#8 remain open and unmerged.


### 5.32 Provider quota reservation expiry safety v1 — corrective proposal (PR #8)

Branch `fix/quota-expiry-reconciliation-v1` is stacked on PR #7. A correctness review found that the original TTL cleanup automatically released reserved capacity even though a synchronous provider operation could still be running or could already have incurred billable usage. PR #8 changes TTL expiry into a stale marker only: expired reservations continue consuming their original window's reserved units and are retained across the window boundary until explicitly reconciled.

A stale reservation may be settled (actual units, defaulting to the full reserved amount) or released only through an explicit caller action representing confirmed no usage. The historical quota bucket is retained while any reservation remains unreconciled. The bounded reservation store therefore fails closed rather than silently freeing uncertain usage. Deterministic tests cover stale capacity retention, denial of additional reservations, explicit release, settlement after TTL and settlement after the window boundary.

This correction does not solve process crashes, multi-worker coordination or durable leases. The ledger remains process-local and in-memory; a production shared backend still needs durable transactional state and lease/fencing semantics. No provider calls, credentials, billing, purchases or deployments are involved. PR #8 is a proposal only and must pass GitHub Actions before review; PRs #1–#8 remain open and unmerged.


### 5.33 Shared provider quota ledger contract v1 — architecture proposal (PR #9)

`docs/specifications/SHARED_PROVIDER_QUOTA_LEDGER_V1.md` defines the storage-neutral correctness contract for evolving the process-local quota manager into a durable ledger shared by multiple workers. It specifies atomic admission, durable reservations, idempotent terminal transitions, original-window accounting, explicit stale/expired handling, lease/fencing boundaries, crash recovery, uncertain provider outcomes, tenant/policy isolation, overrun accounting and a 20-case multi-worker/crash-recovery verification matrix.

The contract explicitly states that a lease or TTL expiry cannot prove that external provider work stopped and cannot release quota. Confirmed usage above the reservation must be recorded as an overrun rather than silently discarded. It also distinguishes ledger idempotency from exactly-once provider execution.

No backend has been selected. PostgreSQL is a candidate consistent with the wider architecture direction, but PostgreSQL/Supabase/Redis remain unapproved and unprovisioned. This increment adds no runtime code, dependency, schema, migration, credential, provider call, billing integration or deployment. The next gate is an evidence-based inventory of the actual runtime and persistence options, followed by a backend decision before implementation. PR #9 is stacked on PR #8; PRs #1–#9 remain open and unmerged.


### 5.34 Provider quota backend selection matrix v1 — decision-support proposal (PR #10)

`docs/specifications/QUOTA_BACKEND_SELECTION_MATRIX_V1.md` compares PostgreSQL, Redis, SQLite, managed-service and in-memory candidates against shared admission atomicity, durability, uncertain-commit retries, reconciliation, isolation, operations, cost and developer parity. It defines weighted criteria and hard correctness gates, plus an evidence checklist before selecting infrastructure.

PostgreSQL is the first candidate to investigate because the wider architecture has proposed it, but that proposal is not evidence of an existing deployment. Backend selection remains deferred; Redis is not added speculatively, SQLite is not assumed suitable for multi-host operation, and in-memory remains for tests/local-only use. No runtime code, dependencies, schema, migrations, services, credentials, provider calls or deployment are introduced. PR #10 is stacked on PR #9; PRs #1–#10 remain open and unmerged.


### 5.35 Provider quota scope taxonomy v1 — decision framework (PR #11)

`docs/specifications/PROVIDER_QUOTA_SCOPE_TAXONOMY_V1.md` defines the scope categories needed before real provider quota policies can be configured: provider-global, account, credential, tenant/organization and resource-specific. It prohibits partitioning a provider-shared limit by TruckFood tenant merely to simplify accounting, requires provider evidence for scope/unit/window semantics, and calls for stable secret-free identity mapping. It records the gap in the current in-memory manager, which is keyed only by exact provider/operation and cannot represent shared scopes across operations or account/credential identities.

No provider or quota scope is selected; no live provider evidence is claimed, and no code, credentials, services, migrations, provider calls or deployment are added. PR #11 is stacked on PR #10 and remains open pending CI/review. PRs #1–#11 remain open and unmerged.


### 5.36 Provider registry implementation-status accuracy (PR #12)

A consistency audit found that `PROVIDER_REGISTRY_V1.md` described the registry as having no runtime implementation, while the stacked provider-runtime work already contains `src/truckfood_providers/registry.py`, a deterministic local manifest loader and selector. The specification now distinguishes that implemented local foundation from a deployed/shared registry service and from real provider integrations.

The manifest fixtures remain synthetic. No real provider is approved or production-enabled; no credentials, external health probes, provider calls, shared database, deployment or billing are introduced. This is a documentation accuracy correction only. PR #12 is stacked on PR #11; PRs #1–#12 remain open and unmerged.


### 5.37 Provider registry malformed-input hardening (PR #13)

A targeted code review of the registry loader/selector found malformed nested JSON values and non-string timestamps that could escape the intended `RegistryError` boundary as generic Python exceptions. The loader now validates nested governance/health objects, capability identity fields, digest format, operation-array shape and declaration maps before selection. Timestamp parsing rejects non-string values explicitly, and selection handles malformed operation/geography/rights structures as fail-closed rejection reasons.

Four regression tests cover malformed governance objects, non-string timestamps, malformed capability operations and invalid digest formatting. The change remains local and dependency-free; no external provider calls, credentials, infrastructure or deployment are introduced. GitHub Actions passed on commit `542e9baf9c0a159d79df8b813ea8b192a70cd5ca` (run #45457170125). No local test execution is claimed. PR #13 is stacked on PR #12; PRs #1–#13 remain open and unmerged.


### 5.38 Adapter dispatcher malformed-selection hardening (PR #14)

A focused audit of the registry-to-adapter boundary found that a malformed or manually constructed `SelectionDecision` could make dispatch raise generic Python exceptions while inspecting capability operations. The dispatcher now validates the selected entry, adapter identity/version, capability declaration, operation list and payload mapping before looking up or invoking a trusted adapter. Invalid inputs return normalized `invalid` results and never invoke the adapter; unsupported but well-formed operations remain distinct.

Four regression tests cover malformed operation entries, missing declarations, invalid adapter identity and non-mapping payloads. This protects the dispatcher boundary even when a decision did not originate from the validated registry loader. No adapter imports, external provider calls, credentials, new dependencies, infrastructure, billing or deployment are introduced. PR #14 is stacked on PR #13, remains open and unmerged, and GitHub Actions run #45498580832 passed on head commit `221effbc50566db6a3f7e9645f8d300e821e7a7a`. CodeRabbit skipped automatic review because reviews are disabled for non-default base branches; no human review is recorded.


### 5.39 Provider execution orchestration contract v1 — proposed (PR #15)

`docs/specifications/PROVIDER_EXECUTION_ORCHESTRATION_V1.md` defines the safe coordination boundary for the existing registry selector, trusted adapter dispatcher, retry executor, circuit breaker and quota manager. It specifies validation and quota admission before invocation, circuit-breaker and retry interaction, idempotency propagation, uncertain-outcome handling, explicit quota reconciliation, normalized results, safe metadata and a 20-case deterministic verification matrix.

This is a contract/documentation increment only. It does not claim that a central coordinator has been implemented. The current quota manager and circuit breaker remain process-local; no durable/shared backend, real provider, credentials, network calls, billing, failover or deployment is introduced. The next implementation increment must add a small in-process coordinator with synthetic adapters and deterministic tests, preserving the contract's fail-closed and uncertain-usage rules.

PR #14 was merged into the PR #13 base branch on 2026-11-27 (merge commit `6f4cd680bee9a77fd772f06061c9a4f83e9c9100`). Its head CI run #34 completed successfully on commit `eb6203c80d0d53c7e1b19f1e301d8485a72f61c1`; no local test execution is claimed. PR #15 is stacked on the updated PR #13 branch; the default `main` branch has not been changed.


### 5.40 Provider execution coordinator v1 — implementation proposal (PR #16)

Branch `feat/provider-execution-coordinator-v1` introduces an in-process `ProviderExecutionCoordinator` that composes the existing trusted adapter dispatcher, retry executor, circuit breaker and optional process-local quota manager. The initial implementation validates selection/request shape, requires a stable reservation ID when quota is configured, fails closed on quota admission errors, executes each retry attempt through circuit-breaker admission, and settles reserved units conservatively whenever provider invocation may have occurred. If no adapter invocation occurred, the reservation is explicitly released. The normalized result includes safe coordinator attempt/invocation/quota metadata.

Synthetic tests cover quota reservation/settlement, missing reservation IDs, malformed selections, missing quota policies and quota release when no trusted adapter is actually entered. A follow-up correctness fix moves the invocation marker into the dispatcher: it is now set only after entering the registered adapter, including adapter exceptions, while selection/registration/operation rejection and circuit-open rejection remain non-invocations. The coordinator consumes this explicit dispatcher metadata instead of assuming that entering the dispatcher means provider work began. The implementation is an initial integration slice, not production readiness: quota and breaker state are process-local; synchronous adapter calls cannot be forcibly cancelled; uncertain outcomes are conservatively charged at the reserved amount rather than reconciled to actual provider usage; no failover or real provider is included. GitHub Actions validation is required; no local tests are claimed. PR #15 was merged into the PR #13 base on 2026-11-27 (merge SHA `75d410dbf7787e6e75945c69ed3502dff5489530`).


### 5.41 Provider quota reconciliation contract v1 — proposal (PR #17)

`docs/specifications/PROVIDER_QUOTA_RECONCILIATION_V1.md` defines a provider-neutral reconciliation lifecycle and evidence rules for reservations. It distinguishes reserved, invocation-confirmed, uncertain, expired-unresolved, settled, settled-overrun, released-confirmed-no-usage and reconciliation-required states; specifies idempotent terminal transitions, conflict handling, secret-free evidence, concurrency fencing, crash recovery and a 20-case verification matrix.

The contract emphasizes that TTL expiry, adapter errors, timeouts and cancellation are not proof of zero usage. Confirmed over-reservation must be recorded as an overrun rather than clamped or discarded. Reconciliation is accounting repair only and must never re-invoke provider work. This is documentation only: no reconciler, shared backend, database selection, migrations, live provider, credentials, billing, deployment or external calls are added. CI validation is pending; no local tests are claimed. PR #16 was merged into the PR #13 base on 2026-11-29 (merge SHA `dd2a0396eac115bceb46252602b873ffcbe2280d`; CI run #41 passed on head `173d6cec23e664bc312c0ae858c3eac950f5a5ef`). The default `main` branch remains unchanged.


### 5.42 Local provider quota reconciliation runtime v1 — PR #18

Branch `feat/local-quota-reconciliation-runtime-v1` implements evidence-based reconciliation in the existing process-local quota manager. The new `reconcile()` API accepts bounded evidence source/reference strings and explicit invocation confirmation. Confirmed no-invocation evidence releases the reservation; confirmed invocation settles validated non-negative actual units; usage above the reservation is recorded as consumed usage and separately surfaced as overrun units. Identical terminal evidence is idempotent and conflicting terminal evidence is rejected without rewriting the original accounting. Reconciliation is accounting-only and never calls adapters or providers.

New synthetic tests cover confirmed no-usage release, under-reservation settlement, zero usage after invocation, overruns, idempotency, conflicts, expiry retention, invalid evidence, unknown IDs and concurrent duplicate reconciliation. The implementation remains process-local/in-memory: no durable crash recovery, shared worker enforcement, backend selection, provider integration, credentials, billing, external calls or deployment are included. GitHub Actions validation is required; no local tests are claimed. PR #17 was merged on 2026-12-01 into the PR #13 stack base (merge SHA `b09ddc0e1374791f667c6d4c87ca49ecbe8ce7e4`). PR #18 was squash-merged on 2026-12-01 (merge SHA `68985de6db7b43f948adf1b64c04d06c18bab165`). GitHub Actions run #45 completed successfully for implementation commit `db0a066ea9010a4147eb5894ff8b49a821b4f9c0`; the subsequent head commit only corrected this project-state wording. No local test execution is claimed. Default `main` remains unchanged.


### 5.43 Coordinator evidence-based quota reconciliation integration v1 — PR #19 validation repair

Branch `feat/coordinator-quota-reconciliation-integration-v1` updates the provider execution coordinator to resolve reservations through the new `QuotaManager.reconcile()` API instead of direct `settle()`/`release()` calls. Adapter-entry confirmation records conservative settlement of the reserved units with stable, bounded evidence identifiers; proven no-invocation dispatch outcomes use confirmed-no-usage evidence to release the reservation. Existing public coordinator quota-state strings are preserved. Synthetic coordinator tests now repeat each terminal reconciliation to assert idempotency.

This increment is a narrow integration change. It does not derive actual provider usage from adapter metadata, add persistent evidence, enable live providers, change retry/failover behavior, or introduce shared storage. Initial CI run #48 failed at the provider runtime tests. The first test adjustment removed a time-varying snapshot comparison, but run #50 exposed a separate implementation defect: the terminal state `released_confirmed_no_usage` was not included in the idempotent terminal-state check. The runtime now recognizes that state and returns the existing accounting snapshot when identical evidence is repeated; conflicting evidence remains rejected. Tests compare stable accounting fields (consumed, reserved and overrun units). A fresh GitHub Actions run is required to verify the fix; no local tests are claimed. PR #18 was merged into the PR #13 stack base on 2026-12-01 (merge SHA `68985de6db7b43f948adf1b64c04d06c18bab165`). Default `main` remains untouched.


### 5.44 Trusted adapter usage reporting contract v1 — PR preparation

`docs/specifications/TRUSTED_ADAPTER_USAGE_REPORTING_V1.md` defines a typed, provider-neutral usage-reporting boundary for explicitly registered trusted adapters. Usage must be supplied through a dedicated integer field, never inferred from arbitrary metadata; zero is distinct from unknown, and booleans/negative/fractional/string values are invalid.

The contract requires the coordinator to observe every retry attempt and aggregate all valid invocation-confirmed usage. If any invocation has unknown or malformed usage, partial totals must not be trusted: the existing full-reservation conservative settlement remains in force. No invocation still permits confirmed-no-usage release. Overruns must flow unchanged into quota overrun accounting. The contract includes a synthetic verification matrix for retries, malformed reports, exceptions, deadlines, forged metadata and idempotency.

This documentation-only contract was merged through PR #20 (merge commit `2bfee25eeb07769b28c2194c239ea3ca4f3a6117`). No live calls, credentials, billing, network access, durable storage or deployment were added. The default `main` branch remains untouched.


### 5.45 Trusted adapter usage reporting runtime v1 — implementation candidate

The runtime now adds a dedicated `usage_units` field to `AdapterResult` and `DispatchResult`. `AdapterResult` rejects booleans, negative values, floats, strings and other non-integer values; `None` means unknown and zero is a valid explicit measurement. The dispatcher forwards only this typed field. A similarly named value inside arbitrary adapter metadata is not used for accounting.

The coordinator accumulates usage from every invocation-confirmed dispatch attempt, including retries. It uses the aggregate only when every invocation reported a valid value. If any attempt has unknown usage, an adapter exception, or an invalid adapter result, the partial sum is discarded for settlement and the complete reservation is charged conservatively. Confirmed no-invocation outcomes still release the reservation. Complete reported usage is settled unchanged, allowing the quota manager to record overruns. Result metadata distinguishes reported, conservative and not-invoked settlement.

Synthetic tests added for strict value validation, explicit zero, forged metadata isolation, retry aggregation, unknown usage on one retry, and overrun accounting. PR #21 (`feat/adapter-usage-reporting-runtime-v1`) was squash-merged into the provider-runtime stack on 2026-12-10 (merge commit `549bee4f1f8ec1eed521f9ea805f60a763c003bd`). GitHub Actions run #57 passed on exact pre-merge HEAD `852daccaca9f015c53f47e533f6fa6e2379e2d51`. No local tests are claimed. This remains process-local accounting based on trusted application adapter reports, not cryptographic/provider billing proof. No live providers, credentials, network calls, billing, durable evidence, multi-worker backend or deployment are included.


### 5.46 Uncertain adapter usage outcome regression coverage — PR #22

The coordinator regression suite now explicitly covers two uncertain adapter-entry outcomes: an adapter raising an exception and an adapter returning a malformed non-`AdapterResult` value. Both cases must retain the dispatcher's confirmed adapter-entry marker, expose only normalized error codes (never exception details), mark usage as unreported, discard any partial usage assumption, and settle the full reserved amount conservatively. Tests also assert that reservations are no longer left outstanding after reconciliation.

This increment adds synthetic regression tests only; it does not change runtime behavior, retry policy, provider integrations, persistence, infrastructure, credentials, billing or deployment. PR #22 (`test/coordinator-usage-uncertain-outcomes-v1`) was squash-merged on 2026-12-10 (merge commit `e145412c4e527e0ff26b1befd30efa256a8321e1`). GitHub Actions run #59 passed on exact HEAD `07fcdd2bf26f9562b0eaad6ded9d1548974048c5`. No local test execution is claimed.


### 5.47 Deadline after adapter entry — quota accounting regression

A synthetic coordinator regression now simulates an adapter that returns only after the execution deadline and cannot provide a usage measurement. The deadline response must not erase the coordinator's independent adapter-entry evidence: the invocation remains classified as attempted, the usage measurement remains unknown, and the complete reservation is settled conservatively rather than released or partially charged. The test also asserts that the reservation is no longer outstanding.

This increment adds a synthetic regression test and corrects the PR #22 merge/CI record above. The first CI run exposed an incomplete synthetic selection fixture (missing its capability declaration), causing the circuit breaker to sanitize a pre-dispatch exception. The fixture now supplies the same declared-operation shape required by the dispatcher; no production runtime change is warranted. No retry policy, provider integration, persistence, infrastructure, credentials, billing or deployment is changed. PR #23 was squash-merged into the provider-runtime stack on 2026-12-13 (merge commit `79c4e4cafe044b787a5cbeede639373a25141a36`); GitHub Actions run #62 passed on exact head `6e1e2e62cc45e21b8d3dd3e10adccb90f38a169f`. No local test execution is claimed. The default `main` branch remains unchanged.


### 5.48 Deadline before a subsequent retry — quota accounting regression

A synthetic coordinator regression covers a transient first adapter result with a valid typed usage report, followed by a backoff that consumes the remaining overall deadline before another attempt can begin. The coordinator must retain the confirmed first invocation, return `execution_deadline_exceeded`, report exactly one adapter attempt, settle the measured usage from that invocation, and release all outstanding reservation units. A retry that never entered the adapter must not be counted as an invocation or poison an otherwise complete usage measurement.

This is test-only coverage using a fake monotonic clock, synthetic adapter and deterministic sleeper. The first CI run exposed an incomplete test setup: the coordinator's conservative default retry safety is `NEVER`, so the test did not opt into an idempotent retry and its sleeper was never reached. The fixture now explicitly declares `RetrySafety.IDEMPOTENT`; no production retry policy or runtime behavior is changed. No provider calls, credentials, billing, persistence, infrastructure or deployment are introduced. GitHub Actions validation is required; no local test execution is claimed. PR #24 was squash-merged on 2026-12-13 (merge commit `71f51d8bca54660734947f1118d9390d9516d871`); GitHub Actions run #65 passed on exact head `f4b886993a3e7d75531134b71dd487c2c5110cd4`. No local test execution is claimed. The default `main` branch remains unchanged.


### 5.49 Deadline before the first adapter attempt — quota release regression

A synthetic coordinator regression advances a fake monotonic clock past the execution deadline before the resilience executor starts its first attempt. The coordinator must return `execution_deadline_exceeded` with zero attempts, retain a confirmed no-invocation classification, release the full quota reservation, and leave consumed, reserved and overrun units at zero. The registered synthetic adapter fails the test if it is entered.

This test-only increment verifies the other side of the deadline boundary alongside the post-entry and between-retry cases. It uses no real provider, credentials, network calls, billing, persistence, infrastructure or deployment. GitHub Actions validation is required; no local test execution is claimed. Branch: `test/coordinator-deadline-before-first-attempt-v1`.


### 5.50 Adapter operation unsupported at dispatch — quota release regression

A synthetic coordinator regression registers a trusted adapter identity that does not implement the operation selected by the provider capability declaration. The dispatcher must reject the operation before entering adapter code; the coordinator must preserve the no-invocation classification, release the complete quota reservation, and leave consumed, reserved and overrun units at zero. The adapter fixture raises if its execution method is entered.

This is test-only coverage for the distinction between an operation declared by provider capability metadata and an operation actually implemented by the registered trusted adapter. It does not change production dispatch behavior, provider integrations, credentials, billing, persistence, infrastructure or deployment. GitHub Actions validation is required; no local test execution is claimed. Branch: `test/coordinator-unsupported-adapter-quota-release-v1`.


### 5.51 Selected adapter is not registered — quota release regression

A synthetic coordinator regression selects an adapter identity/version that is absent from the trusted in-process dispatcher registry while the provider capability declaration marks the requested operation as supported. Dispatch must return `trusted_adapter_not_registered` without entering provider code; the coordinator must retain a confirmed no-invocation classification, release the full reservation, and leave consumed, reserved and overrun quota units at zero.

This test-only increment distinguishes a missing trusted runtime registration from an adapter that is registered but lacks the requested operation (section 5.50). It does not change production dispatch behavior or introduce provider calls, credentials, billing, persistence, infrastructure or deployment. GitHub Actions validation is required; no local test execution is claimed. Branch: `test/coordinator-unregistered-adapter-quota-release-v1`.


### 5.52 No provider selected — quota admission boundary regression

A synthetic coordinator regression supplies a valid execution request but a selection decision with no selected provider. The coordinator must reject with `provider_selection_invalid` before quota admission or resilience execution, report zero attempts and no invocation, and leave consumed, reserved and overrun quota units at zero. A registered synthetic adapter fails if execution is entered.

This test-only increment verifies that the quota lifecycle begins only after a provider has actually been selected. It does not change production behavior or introduce provider calls, credentials, billing, persistence, infrastructure or deployment. GitHub Actions validation is required; no local test execution is claimed. Branch: `test/coordinator-no-selection-quota-boundary-v1`.


### 5.53 Invalid execution request — quota admission boundary regression

Synthetic coordinator regressions cover an empty operation and a non-mapping payload after a provider has been selected. Both must return `execution_request_invalid` before quota admission or resilience execution, with zero attempts, no provider invocation, no reservation identifier and consumed, reserved and overrun quota units all remaining zero. A registered synthetic adapter fails if execution is entered.

This test-only increment verifies that malformed execution input cannot create a quota reservation. It does not change production behavior or introduce provider calls, credentials, billing, persistence, infrastructure or deployment. GitHub Actions validation is required; no local test execution is claimed. Branch: `test/coordinator-invalid-request-quota-boundary-v1`.

## Production plan — 24/12/2026

Foi adicionado `docs/PRODUCTION_PLAN.md`, com o plano de execução do MVP até produção, gates por fase, decisões reservadas ao André, riscos, estimativas e critérios de lançamento. Estado atual: fundação de providers e testes sintéticos existente na base empilhada; segundo o último teste local reportado pelo Muse (17/12/2026), 114 testes passaram e os exemplos válidos foram verificados. Esta atualização documental não representa nova execução de testes. Ainda não existe aplicação, backend/base de dados de produto, mapa integrado ou provider real ligado. A cadeia #1–#13 continua por integrar na `main`; a primeira execução do plano é a auditoria prévia e integração sequencial controlada.
