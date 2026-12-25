# Provider Cost Reality — Zero-Cost Beta Baseline

**Status:** Phase 1 cost decision record  
**Reviewed:** 2026-12-25  
**Target:** €0/month external operating spend until beta, excluding costs not yet incurred/approved (developer time, existing personal equipment/connectivity, and any future infrastructure decision).

This is a cost-control architecture, not a promise that a public free service has an SLA or will remain free forever. No account was created, paid plan activated or spend authorized by this document.

## 1. Approved €0/month beta candidate stack

| Layer | Candidate / decision | Cost evidence | Limits / risks | Storage and reuse | Status |
|---|---|---|---|---|---|
| Map rendering | MapLibre client + public OpenFreeMap vector tiles | **VERIFIED — Muse 2026-12-25:** public instance checked as free, no key/registration, no view cap, commercial use allowed; attribution required. | No SLA; service/terms can change. Does not provide geocoding or routing. | Tiles are display infrastructure, not TruckFood's location database. Follow attribution and current terms. | **USE FOR BETA**, with replaceable endpoint and failure handling. |
| Location search | Search TruckFood's own curated/approved records | No external geocoding request cost in the proposed design. | Search quality limited to our seeded coverage; requires normalized names/aliases and coordinates. | Search only records we own or are permitted to use. Preserve provenance per field. | **USE NOW**. |
| Location seed | OSM + manual TruckFood curation + moderated community reports | OSM data available under ODbL; no per-record API price is claimed. | Data extraction, update, hosting, moderation and quality assurance still consume resources. Public OSM services are not assumed to be unlimited production infrastructure. | ODbL obligations/attribution apply; maintain source IDs and lineage. Community submissions require terms/consent. | **USE NOW**, subject to source registry rules. |
| Backend/database | Supabase Free tier | **TO VERIFY — Phase 3.** No current capacity or zero-cost guarantee asserted here. | Need workload tests for database, storage, egress, auth, backups, quotas, sleeping/availability and upgrade triggers. | Define export/backup and migration strategy before relying on it. | **CANDIDATE ONLY**, not approved as a cost guarantee. |
| Truck routing | openrouteservice `driving-hgv` | **VERIFIED — Muse 2026-12-25:** Standard free plan reported around 2,000 directions/day; exact account quota to confirm. | Account registration required; quota/terms may change; no real-time traffic; profile/coverage must be tested. | Keep behind provider adapter; persist outputs only if provider terms allow. | **POST-MVP CANDIDATE**, not part of MVP v1 promise. |
| Geocoding | Own-location search first; Photon self-host or openrouteservice later | No external cost for own-record search. Self-host has infrastructure cost; hosted provider quotas/terms pending. | Own search only covers known records; external providers introduce quotas and storage conditions. | Do not store third-party geocoder results until terms allow. | **OWN SEARCH NOW; EXTERNAL EVALUATION LATER**. |

## 2. Public services: verified facts and operational caveats

### OpenFreeMap

**VERIFIED — Muse, 2026-12-25:** the checked public instance was free, required no key or registration, had no view cap, allowed commercial use with attribution and offered no SLA. It serves vector tiles for MapLibre only.

Decision: use for beta display, not as a guaranteed production dependency. Keep the tile URL/style configurable. If reliability or terms become unacceptable, disable the map gracefully or evaluate self-hosting.

Self-hosting is not automatically €0: compute, storage, bandwidth, updates, monitoring and maintenance must be costed.

### Nominatim

**VERIFIED — Muse, 2026-12-25:** public Nominatim is limited to at most one request per second for the whole application; autocomplete/heavy use is not allowed and access can be revoked.

Decision: do not use the public endpoint as the app's production geocoder. Do not attempt to multiply the shared allowance by sending requests from individual clients. Search TruckFood's own approved location records instead.

### openrouteservice

**VERIFIED — Muse, 2026-12-25:** `driving-hgv` supports truck-related dimensions/weight/ADR parameters. The Standard free plan was reported at approximately 2,000 directions/day; exact quota must be confirmed in the account. No real-time traffic.

Decision: post-MVP candidate behind the provider adapter. Creating an account is an André-owned action and is not authorized by this document. Do not make route guidance a TruckFood MVP v1 promise.

## 3. What can create costs

| Cost trigger | Why it may become payable | Required decision |
|---|---|---|
| Map tile volume / SLA / commercial support | Public OpenFreeMap has no SLA; a hosted commercial service or self-hosted infrastructure may be needed. | André approves provider, budget and terms before activation. |
| Self-hosted maps / Photon / OSM extracts | Compute, storage, bandwidth, updates, backups and monitoring. | André approves infrastructure and recurring budget. |
| Hosted geocoding | Per-request pricing, quotas or account requirements; storage rights may differ by plan. | André approves provider, plan, limits and data-use terms. |
| Truck routing | Free quotas may be exceeded; paid tier or alternative infrastructure may be required. | André approves registration, provider, quota and any spend. |
| Google Places / HERE / TomTom | Commercial API usage and/or contract requirements; potential storage restrictions. | Explicit provider and budget decision by André; not in zero-cost baseline. |
| Supabase beyond Free limits | Database, storage, egress, compute, backups or team features may require upgrade. | Phase 3 capacity evidence followed by André's explicit upgrade decision. |
| Data partnerships / commercial feeds | Licence, access, service or redistribution fees may apply. | Written terms and André's approval before ingestion/payment. |
| Monitoring, email, SMS, analytics, app distribution and domain | Free allowances may be limited or unavailable; app-store and domain fees may apply. | Separate decision by André; none assumed in this phase. |

## 4. Zero-cost guardrails

1. No paid provider, paid plan, account upgrade or external contract without André's explicit approval.
2. No hidden dependency on a paid Google Places/Maps request path.
3. No public Nominatim production dependency.
4. No routing promise in MVP v1; openrouteservice remains post-MVP and adapter-bound.
5. Map display failure must not make curated location records unavailable.
6. Store TruckFood-owned facts and provenance; do not assume external provider results may be cached or redistributed.
7. Define usage budgets and a kill switch before enabling any quota-bound external API.
8. Re-evaluate free-tier limits at Phase 3 and before beta; free tier is not an SLA.

## 5. Phase 3 validation required for Supabase

Before choosing Supabase Free:
- estimate active users, concurrent sessions and location/report write volume;
- measure database/storage/egress needs using realistic seed and test data;
- verify current Free plan quotas and suspension/availability behaviour;
- test authentication, backups/export and recovery;
- identify upgrade thresholds and prevent surprise billing;
- document migration/exit path.

Until then, Supabase Free is a candidate, not an approved guarantee of €0/month.

## 6. Cost conclusion

The proposed beta stack is **MapLibre + OpenFreeMap for map display, TruckFood-owned search and OSM/manual/community seed data**. This is the intended €0/month baseline based on Muse's 2026-12-25 findings, subject to public-service terms and operational availability.

Supabase Free remains pending Phase 3. openrouteservice is a post-MVP routing candidate, not an active dependency. Any move to paid APIs, hosting, commercial feeds, domains, publication or upgraded infrastructure requires André's explicit decision.

A public free endpoint can have a €0 invoice and still carry material availability, quota, licensing and continuity risk. Cost control must not be confused with production-grade guarantees.
