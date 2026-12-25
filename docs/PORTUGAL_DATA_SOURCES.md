# Portugal Data Sources — Phase 1 Decision Matrix

**Status:** Phase 1 decision record (documentary; no provider integration)  
**Last reviewed:** 2026-12-25  
**Market scope:** Portugal, initial controlled geographic coverage  
**Evidence convention:** **VERIFIED — Muse, 2026-12-25** means supplied field research/measurement by Muse on that date. **TO VERIFY** means no current primary-source/legal/contractual confirmation is claimed here.

## 1. Executive decision

TruckFood should launch its first data seed from **OSM + TruckFood-curated records + community confirmation**, not from a single commercial POI feed or an assumed official nationwide feed.

The product rule is **quality over quantity**. A map marker is not proof of truck access, capacity, opening, safety, facilities or legal permission. Unknown stays unknown; unverified records must never be displayed as confirmed.

### Portugal baseline measured by Muse

**VERIFIED — Muse, 2026-12-25 (Overpass query):**
- 460 Portuguese objects tagged as service/rest areas using `highway=services/rest_area`.
- 149 parking objects tagged for heavy vehicles using `amenity=parking` plus `hgv=yes/designated`.

These are counts of matching OSM tags at query time, not an audit of unique physical sites, completeness, operating status or actual truck suitability. Tagging is sparse and inconsistent; absence of a tag is not proof that trucks are prohibited. The 149 figure is a deliberately narrow tag-based subset, not a national inventory.

## 2. Decision matrix

| Category | Candidate source | Licence / reuse | Cost and limits | Storage / reuse | Portugal coverage | Risk | Phase 1 verdict |
|---|---|---|---|---|---|---|---|
| Heavy-truck parking | OSM; TruckFood field curation; community | OSM data: ODbL; attribution and applicable database obligations must be respected. Community submissions need explicit product terms/consent. | OSM data has no per-record API price; extraction, hosting, moderation and verification still cost engineering/operations. Public endpoints are not an unlimited production backend. | Store OSM-derived data with source/provenance and ODbL compliance. Store TruckFood observations separately with author/time/evidence and consent. Do not copy third-party page text/photos without permission. | **VERIFIED — Muse 25-12-2026:** 149 matches for `amenity=parking` + `hgv=yes/designated`; not a complete inventory. | Sparse tags, stale capacity/services, access/height/weight restrictions, duplicates, false confidence. | **USE NOW** as discovery seed only; confirm each location before showing it as truck-confirmed. |
| Service/rest areas | OSM; concessionaire websites as discovery references; TruckFood/community | OSM: ODbL. Concessionaire page/data reuse and commercial rights **TO VERIFY per operator**. | OSM discovery has no per-record charge; updates and verification are not free. No official complete feed confirmed. | OSM with attribution/provenance. Concessionaire pages only as human discovery references until written/clear reuse permission and permitted fields are confirmed. | **VERIFIED — Muse 25-12-2026:** 460 OSM matches for `highway=services/rest_area`; count is tag-based. | Completeness, current services, direction-of-travel access, heavy-vehicle capacity and overnight rules. | **USE NOW** for OSM discovery; **EVALUATE** operator feeds only after reuse review. |
| Restaurants / food | OSM; direct restaurant submissions; TruckFood community; operator contact | OSM ODbL. Direct submissions require clear permission for submitted text/media and privacy-safe terms. Any third-party directory licence **TO VERIFY**. | No cost claim for future moderation, support or ingestion. Avoid paid POI APIs in the zero-cost beta. | Prefer TruckFood-owned factual fields and source links; OSM-derived data remains traceable and ODbL-compliant. No bulk copying of commercial directory content. | No complete official nationwide restaurant feed identified in Muse's research; local completeness **TO VERIFY**. | A restaurant existing does not prove truck access, parking, opening hours or suitability for drivers. | **USE NOW** for manually verified seed and community submissions; no external commercial POI dependency. |
| Road / vehicle restrictions | IMT; Diário da República; Infraestruturas de Portugal; municipal notices; concessionaires | Official publication is a source of reference, not blanket permission to republish datasets. Dataset-specific licence/reuse and legal interpretation **TO VERIFY**. | Access price/API quotas not established here. Human legal review and ongoing monitoring have operational cost. | Store normalized facts, source URL/reference, publication/effective dates, scope and verification. Do not ingest a web page as an automatic routing rule without legal and technical review. | National/legal sources exist, but no unified, ready-to-use live heavy-truck restrictions feed confirmed. | High consequence: exceptions, time windows, vehicle class, temporary works, legal amendments and outdated notices. | **EVALUATE** for controlled informational records; **REJECT** autonomous legal routing claims in MVP v1. |
| Map tiles | MapLibre client + OpenFreeMap public instance | **VERIFIED — Muse 25-12-2026:** public instance stated to be free, commercial use allowed, no key/account, no view cap; attribution required; no SLA. Confirm current service terms before production reliance. | **VERIFIED — Muse 25-12-2026:** €0 access at measured/researched terms; no SLA. Self-hosting introduces infrastructure/operations cost. | Tiles are rendered by MapLibre; do not treat tiles as TruckFood POI data. Follow attribution and service terms. Self-host only after infrastructure/cost decision. | Portugal coverage via underlying vector map; local feature completeness **TO VERIFY**. | Public service can change or fail; no SLA; style/data coverage may not fit truck-specific needs. | **USE NOW** for beta map display, with attribution and graceful failure; keep tile source replaceable. |
| Geocoding / search | TruckFood's own curated-location search; later evaluate openrouteservice geocoding or self-hosted Photon | Own records: TruckFood controls its own submitted/verified fields subject to user terms. External provider terms **TO VERIFY** before use. | Own-record search avoids per-request external geocoding cost. | Search only TruckFood-owned/approved records; retain their provenance. Do not persist external geocoder results until storage rights are confirmed. | Coverage equals seeded records; expand through verified submissions. | Poor address normalization, misspellings, duplicates, dependency on external limits. | **USE NOW:** search our own locations. **EVALUATE:** Photon self-host / openrouteservice geocoding later. |
| Geocoding — public Nominatim | Public Nominatim endpoint | Public service policy is restrictive; production suitability must follow its current usage policy. | **VERIFIED — Muse 25-12-2026:** maximum 1 request/second for the entire app, no autocomplete/heavy use, access revocable. | Not a production geocoding backend; do not build a dependency or store results on an assumed unrestricted basis. | Global coverage does not remove usage constraints. | Single shared app-wide throughput limit, revocation and policy breach. | **REJECT for production app**; at most controlled manual research if policy permits. |
| Truck routing | openrouteservice `driving-hgv` candidate; later HERE/TomTom evaluation | Provider terms and storage/caching rights **TO VERIFY** against selected plan and use. | **VERIFIED — Muse 25-12-2026:** Standard free plan reported around 2,000 directions/day; exact quota must be checked in the account. Account registration is André's decision. No real-time traffic. | Keep behind provider adapter. Do not persist provider outputs unless terms allow. No routing promise in MVP v1. | Portugal coverage/quality for relevant HGV profiles **TO VERIFY by route tests**. | Quotas, profile restrictions, no live traffic, data accuracy and contractual changes. | **EVALUATE post-MVP** behind adapter; **NOT IN MVP v1**. |

## 3. Source-specific findings and boundaries

### OpenStreetMap

**VERIFIED — Muse, 2026-12-25:** Overpass returned the two counts above. OSM is a discovery and geographic seed, not a verified truck-safety database. ODbL attribution and database obligations must be implemented correctly; this document does not replace a legal review of the intended database combination/distribution model.

Every imported object should retain at least its OSM element type/ID, source URL or query provenance, retrieval timestamp, tags used, and a review state. Preserve the distinction between an OSM tag and a TruckFood-verified fact.

### OpenFreeMap + MapLibre

**VERIFIED — Muse, 2026-12-25:** the public OpenFreeMap instance was checked as free to use without key or registration, with commercial use allowed, no view limit, attribution required and no SLA. It supplies vector map tiles for MapLibre; it does not supply geocoding or routing.

Decision: use as the beta display layer, not as the source of truth for locations. Keep the style/tile endpoint configurable. A self-hosted fallback is a future option, not a zero-cost assumption: hosting, updates, storage and operations must be costed.

### Nominatim

**VERIFIED — Muse, 2026-12-25:** public endpoint limit is one request per second for the whole application; no autocomplete/heavy use; access can be revoked. Therefore it is not suitable as TruckFood's production-app geocoder. Do not evade the limit by distributing requests across clients or endpoints.

### openrouteservice

**VERIFIED — Muse, 2026-12-25:** `driving-hgv` supports truck-related vehicle parameters including dimensions, weight and ADR; Standard free plan was reported at approximately 2,000 directions/day, subject to confirmation in the account. No real-time traffic. Registration and account creation are André's decision.

Decision: candidate for post-MVP routing only, behind the existing provider adapter boundary. The free quota and commercial terms must be rechecked before activation.

### Official and concessionaire sources

**VERIFIED — Muse, 2026-12-25:** `dados.gov.pt` is the central catalogue; Infraestruturas de Portugal publishes open datasets including national-road-network geometry. Muse did not find a ready, complete official dataset for heavy-truck service areas/parking with capacity and services. IMT and Diário da República are legal/regulatory references. Concessionaires such as Brisa and Auto-Estradas do Atlântico publish service-area information, but commercial reuse must be confirmed before ingestion.

Decision: use official/legal and concessionaire pages as discovery/verification references. Do not bulk-ingest concessionaire content or claim commercial reuse until terms/permission are confirmed.

## 4. Initial seed geography

### Proposed pilot: A1 corridor, Lisboa–Porto

**PROPOSAL — TO VERIFY, not a measured density conclusion.** Start with the A1 Lisboa–Porto corridor because it gives a bounded north-south pilot on a major freight axis and is operationally easier to curate than a nationwide rollout. Muse's 460 national OSM service/rest-area count does not establish how many lie on or near the A1. Before freezing the corridor, run and retain a corridor-bounded Overpass extract, deduplicate physical sites and inspect access from both directions.

A2 (Lisboa–Algarve) is a possible second corridor, not part of the initial commitment. The final zone remains André's decision.

### First seed size and selection

Target **20–40 candidate physical locations** for the first curated seed (order of tens, not thousands). This is a workload target, not a claim that 20–40 already verified truck stops exist on the A1. If fewer pass validation, publish fewer; never lower the evidence threshold to hit the target.

Prioritize:
1. OSM service/rest-area candidates along the corridor and nearby approaches.
2. Truck parking candidates with explicit heavy-vehicle tags.
3. Concessionaire-listed facilities as human discovery leads only.
4. Directly confirmed independent restaurants/parking facilities near the corridor.

### Validation gate before a location is shown as confirmed

A record can be marked **CONFIRMED** only when:
- physical place and coordinates are checked against at least one traceable source;
- truck access is explicitly evidenced (operator confirmation, authoritative sign/rule, or direct field/community confirmation with evidence); unknown is not allowed to become yes;
- direction/access route and any material vehicle constraints are recorded or explicitly unknown;
- capacity, overnight permission, opening hours, toilets, showers, food and fuel are individually marked known/unknown with source and timestamp;
- source identity, evidence link/reference, verification method, verifier and date are retained;
- conflicting or stale evidence is flagged and the record is downgraded until resolved.

An OSM tag alone may make a location a **CANDIDATE**, never **CONFIRMED**. Community reports need corroboration for safety-critical claims; report count alone is not proof. Display freshness and confidence to users.

## 5. Phase 1 exit criteria

Phase 1 is complete only when all of the following are evidenced in the repository:
1. This matrix records source, licence/reuse, cost/limits, storage, PT coverage, risk and verdict for every required category.
2. Each source in the registry has an owner/status, provenance, date reviewed and unresolved legal/technical questions.
3. The A1 pilot corridor has a retained query boundary, deduplicated candidate count and a documented reason for the final seed scope; any count not yet measured remains explicitly pending.
4. A first seed list has a realistic candidate count and per-location validation state; no unverified candidate is represented as confirmed.
5. The confirmation checklist and evidence fields are defined and applied to every published seed record.
6. €0/month beta assumptions are documented with service dependencies, no-SLA risks and a fallback/disable strategy.
7. No account is registered, paid plan activated, external data ingested under unclear rights, or service published without André's explicit decision.

## 6. Decisions reserved for André

- Final initial corridor/zone: A1 Lisboa–Porto, A2, or a smaller segment.
- Whether Muse may create accounts in free services such as openrouteservice; account registration is not authorized by this document.
- Whether to contact concessionaires for written reuse permission or data partnership.
- Whether to accept any non-zero recurring or one-off infrastructure cost.
- Any public launch, app-store publication, domain, monetization or external contractual commitment.

## 7. Evidence ledger

| Claim | Status | Date / owner | Boundary |
|---|---|---|---|
| 460 OSM service/rest-area tag matches in Portugal | **VERIFIED** | Muse, 2026-12-25 | Query result, not audited unique sites |
| 149 OSM heavy-truck parking tag matches | **VERIFIED** | Muse, 2026-12-25 | Narrow tag subset, not national completeness |
| OpenFreeMap public instance free/no key/no view cap/commercial use/attribution/no SLA | **VERIFIED** | Muse, 2026-12-25 | Recheck terms and operational availability before production reliance |
| Nominatim public limit and restrictions | **VERIFIED** | Muse, 2026-12-25 | Not production-app recommendation |
| openrouteservice HGV profile and approximate Standard directions quota | **VERIFIED** | Muse, 2026-12-25 | Exact account quota/terms still to verify; no account created |
| No complete official PT truck-stop feed found in research | **VERIFIED AS RESEARCH RESULT** | Muse, 2026-12-25 | Not proof that no private/local dataset exists |
| A1 has enough suitable sites for 20–40 seed | **TO VERIFY** | Pending corridor extract and manual audit | Target size only, not a measured availability claim |
| Concessionaire commercial reuse | **TO VERIFY** | Pending operator terms/permission | Discovery reference only |
| Supabase free-tier fit and limits | **TO VERIFY** | Phase 3 | No capacity or cost guarantee |

## 8. Conclusion

The Phase 1 decision is to start with a small, auditable Portuguese seed built from OSM discovery, TruckFood-owned curation and community confirmation. Use OpenFreeMap + MapLibre for map display and search only TruckFood's own approved locations. Keep geocoding and routing replaceable; do not use public Nominatim in production and do not promise truck routing in MVP v1.

The product must prefer an honest empty result over an unsafe or falsely confirmed result.
