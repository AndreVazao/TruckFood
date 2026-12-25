# TruckFood — Source Registry

**Version:** 1.1.0  
**Status:** Phase 1 decision baseline — Portugal  
**Reviewed:** 2026-12-25  
**Evidence owner:** Muse (field research); commercial/legal approvals remain pending where stated.

This registry separates discovery, approved seed use, deferred evaluation and rejected MVP dependencies. Approval for discovery does not mean approval for unrestricted copying, commercial reuse or safety-critical decisions.

## Status definitions

- **APPROVED — SEED:** may be used for the stated limited purpose, subject to listed licence/provenance rules.
- **DISCOVERY ONLY:** may guide a human researcher; do not bulk-ingest or republish its content.
- **EVALUATE LATER:** candidate for a later phase; no integration/account activation authorized.
- **REJECTED FOR MVP:** do not make the MVP depend on it for the stated purpose.
- **PENDING:** insufficient evidence or permission to approve.

## Approved seed sources

| Source | Role approved | Status | Licence / reuse boundary | Required provenance and controls |
|---|---|---|---|---|
| OpenStreetMap (OSM) | Geographic discovery seed for parking, service/rest areas, restaurants and map context | **APPROVED — SEED** | ODbL applies. Attribution and applicable database obligations must be respected. This approval is not a blanket legal opinion for every combination/distribution model. | Keep OSM element type/ID, source URL/query, retrieval time, relevant tags and review status. OSM tags alone never establish truck suitability or CONFIRMED status. |
| TruckFood manual curation | Product-owned verification of physical locations, truck access, capacity and services | **APPROVED — SEED** | Use independently gathered facts and references. Do not copy third-party protected text/photos without permission. | Record verifier, date, method, evidence/source, confidence, freshness and field-level known/unknown values. |
| TruckFood community | Reports, corrections, observations and confirmations | **APPROVED — SEED, controlled** | Submission terms, consent, moderation and media permissions must be in place before accepting public submissions. | Keep author/account reference, timestamp, evidence, moderation state and corroboration. Community assertion is not automatically verified truth. |

## Discovery-only sources

| Source | Discovery role | Status | Reuse boundary / unresolved issue |
|---|---|---|---|
| Brisa and other concessionaires | Find service areas, facilities, parking and operator contacts | **DISCOVERY ONLY** | Muse verified that operator pages publish service-area information. Commercial reuse, copying, API/feed access and update rights are **TO VERIFY** per operator. Human reference only until cleared. |
| Auto-Estradas do Atlântico and other concessionaires | Discover service/rest areas and reported services | **DISCOVERY ONLY** | Same restriction: do not bulk-ingest or reproduce page content until reuse permission/terms are confirmed. |
| dados.gov.pt catalogue | Discover official datasets | **DISCOVERY ONLY / DATASET REVIEW** | Catalogue is a discovery index, not one licence for all datasets. Review each dataset's licence, update, attribution and storage conditions individually. |
| Infraestruturas de Portugal | National-road geometry and operational data discovery | **DISCOVERY ONLY / DATASET REVIEW** | Open datasets are reported by Muse; check the specific dataset licence and suitability before ingestion. Not a complete truck-stop feed. |
| IMT and Diário da República | Legal/regulatory source and legal verification | **DISCOVERY ONLY / REFERENCE** | Validate current text, scope, effective date and exceptions. Do not translate pages directly into automatic routing rules without legal review. |

## Deferred / rejected providers

| Source | Intended capability | Status | Reason |
|---|---|---|---|
| Public Nominatim endpoint | App geocoding/autocomplete | **REJECTED FOR PRODUCTION MVP** | **VERIFIED — Muse 2026-12-25:** 1 request/second maximum for the whole app; no autocomplete/heavy use; access revocable. Use TruckFood-owned location search instead. |
| Google Places / Google Maps Platform | POI, restaurant and map enrichment | **REJECTED FOR ZERO-COST MVP BASELINE; RE-EVALUATE ONLY BY DECISION** | Usage pricing and provider terms create cost and storage/reuse constraints. Exact current commercial exposure for TruckFood workload has not been validated in this phase. |
| HERE | Truck routing / map data | **EVALUATE LATER** | Paid/commercial terms, quotas, storage and expected workload need a deliberate cost/contract decision. |
| TomTom | Truck routing / map data | **EVALUATE LATER** | Paid/commercial terms, quotas, storage and expected workload need a deliberate cost/contract decision. |
| openrouteservice | HGV routing and possible geocoding | **EVALUATE POST-MVP** | Muse reports a free Standard quota and HGV profile, but exact quota must be confirmed in an account; no account creation authorized. No real-time traffic. |
| Photon self-host | Geocoding | **EVALUATE LATER** | Requires hosting, updates and operational ownership; cost and deployment profile not validated. |
| Supabase | Backend/database | **PENDING PHASE 3 VALIDATION** | Free tier is a candidate only; actual limits, workload fit, backups, egress, storage and upgrade triggers must be tested. |

## Source approval rules

A source may be promoted only after review of:
1. Licence and commercial reuse permission.
2. Attribution and share-alike/database obligations.
3. Coverage and known omissions in Portugal.
4. Update frequency, freshness and deprecation behaviour.
5. Access method, quotas, rate limits and cost.
6. Storage, caching, derived-data and redistribution rights.
7. Provenance fields and reproducible retrieval.
8. Quality, confidence and conflict handling.
9. Failure mode and replaceability.
10. A named owner and review date.

## Safety and confidence rules

- An external map marker is not evidence of heavy-vehicle access.
- Unknown is a valid field value; never infer yes from absence of a restriction tag.
- OSM-only records are **CANDIDATE**, not **CONFIRMED**.
- Concessionaire pages are discovery references until reuse is cleared.
- Community reports require moderation and corroboration for safety-critical claims.
- Legal restrictions need source, scope, effective dates and review; no autonomous legal-routing promise in MVP v1.
- Preserve source lineage when records are merged or corrected.

## Evidence notes — 2026-12-25

- **VERIFIED — Muse:** Overpass Portugal query returned 460 `highway=services/rest_area` matches and 149 `amenity=parking` + `hgv=yes/designated` matches. These are tag counts, not a complete or quality-audited inventory.
- **VERIFIED — Muse:** OpenFreeMap public instance terms were checked as free/no key/no registration/no view cap/commercial use allowed with attribution and no SLA. Recheck before production dependence.
- **VERIFIED — Muse:** public Nominatim policy constraints make it unsuitable for the production app.
- **VERIFIED — Muse:** openrouteservice `driving-hgv` and an approximate Standard directions quota were identified; exact account quota remains pending.
- **VERIFIED — Muse:** no ready, complete official nationwide heavy-truck parking/service-area feed was found in the research pass. This is a bounded research finding, not proof no dataset exists.
