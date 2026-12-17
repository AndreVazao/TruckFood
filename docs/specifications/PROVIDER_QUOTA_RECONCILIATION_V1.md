# Provider Quota Reconciliation Contract v1

**Status:** Contract implemented for deterministic process-local reconciliation; shared/durable ledger remains unimplemented.  
**Scope:** Safe reconciliation of reservations made by the current process-local quota manager and future durable implementations.

## 1. Purpose

Reservation admission prevents concurrent calls from exceeding configured budget before dispatch. A reservation is not proof of provider usage, and expiry is not proof that provider work stopped. Reconciliation resolves a reservation into a terminal accounting state using explicit evidence.

## 2. State model

The implementation-neutral states are:

- `reserved`: capacity admitted; invocation may not have started yet.
- `invocation_confirmed`: trusted adapter boundary was entered; provider usage is possible.
- `uncertain`: invocation may have occurred but outcome/evidence is incomplete.
- `expired_unresolved`: TTL passed without authoritative evidence; capacity remains charged/reserved.
- `settled`: usage recorded at or below reservation.
- `settled_overrun`: confirmed usage exceeds reservation; excess is recorded separately and surfaced.
- `released_confirmed_no_usage`: evidence establishes no provider invocation/usage.
- `reconciliation_required`: terminal transition could not be durably confirmed; caller must not silently retry a billable operation.

The process-local manager implements evidence-based settlement/release, expiry markers, idempotent terminal evidence, conflict detection and overrun accounting. `invocation_confirmed`, `uncertain`, `expired_unresolved`, and `reconciliation_required` remain conceptual states rather than a complete durable state machine.

## 3. Evidence and transitions

1. Before adapter entry, a trusted dispatcher rejection or circuit-breaker admission rejection can support release, provided the coordinator can prove the provider invocation boundary was not crossed.
2. Adapter entry, timeout, cancellation, process interruption, transport failure, or malformed provider response are not proof of zero usage. These outcomes must remain reserved/uncertain or be conservatively settled.
3. TTL expiry changes only the stale marker. It must not release budget or delete unresolved records.
4. Settlement requires a validated non-negative integer usage quantity and evidence source. Usage within reservation settles and releases unused reserved capacity.
5. Confirmed usage above reservation must be recorded as an overrun. It must not be discarded, clamped to the reservation, or cause the reservation to be treated as a successful under-budget settlement.
6. Repeated reconciliation with the same stable reservation identifier and same terminal evidence is idempotent. Conflicting terminal evidence returns a conflict and never rewrites history silently.
7. If backend settlement fails or its commit outcome is unknown, the operation returns reconciliation-required and the reservation remains conservatively accounted until a read/repair establishes its state.

## 4. Required record fields (secret-free)

- reservation identifier;
- provider identity and operation;
- quota scope identifier (opaque, stable, non-secret);
- cost-unit definition/version;
- reserved units and original quota-window identifier;
- creation time, expiry and state;
- invocation boundary evidence (boolean plus timestamp when known);
- settlement units and overrun units when available;
- evidence source/type and reference (redacted/secret-free);
- terminal transition timestamp and revision/version;
- sanitized reason code.

Never store credentials, tokens, raw provider payloads, user secrets, or exception text in ledger records.

## 5. Concurrency and recovery requirements

- Reservation and terminal transitions must be atomic in a shared backend.
- Reconciliation uses optimistic revision checks or equivalent fencing to prevent stale workers from overwriting newer states.
- Expired unresolved reservations remain counted in their original window.
- Recovery scans are bounded, paginated, rate-limited and resumable; one failure must not block all records.
- Reconciliation is separated from provider retry: repairing accounting must not re-invoke provider work.
- Stable reservation identity must be persisted before any potentially billable invocation if crash recovery is expected.
- Backend uncertainty is fail-closed for new admission within the affected scope.

## 6. Verification matrix

| Case | Expected accounting result |
|---|---|
| Reservation created, dispatcher rejects before adapter entry | Release only with proof of no invocation |
| Circuit breaker rejects before adapter entry | Release only with proof of no invocation |
| Adapter entered and returns success | Settle reported/validated units |
| Adapter entered and returns error | Usage remains uncertain unless provider evidence says otherwise |
| Adapter entered then timeout/cancel | Unresolved/uncertain; never auto-release |
| TTL expires while invocation unresolved | Keep capacity reserved in original window |
| Usage equals reservation | Settle, no overrun |
| Usage lower than reservation | Settle actual; release difference |
| Usage exceeds reservation | Record overrun and alert/flag |
| Same terminal reconciliation repeated | Idempotent success |
| Conflicting terminal evidence | Conflict; preserve first terminal record |
| Settlement backend unavailable | Reconciliation required, fail closed |
| Commit outcome unknown | Read/repair; do not assume failure or success |
| Crash before adapter entry | Recover and release only with durable proof |
| Crash after adapter entry | Recover as uncertain |
| Stale worker attempts transition | Revision/fencing rejects stale write |
| Scope or policy identity mismatches | Reject reconciliation |
| Invalid units or evidence fields | Reject, no state mutation |
| Recovery batch partial failure | Continue other records; retry failed item |
| Ledger record contains secret/raw payload | Verification fails; redact and prevent persistence |

## 7. Implementation boundary and rollout

The initial local implementation is deterministic and provider-free, uses an injected clock and explicit evidence arguments, and has tests for expiry, confirmed no-use release, actual usage, overrun, evidence validation, idempotency and concurrent repeat reconciliation. It remains process-local; crash recovery simulation and shared durability are not implemented. Do not select or provision a database in this increment. Shared durable enforcement remains blocked on a separate backend decision and threat/operations review. No live provider calls, credentials, billing, external services or deployment are authorized by this contract.
