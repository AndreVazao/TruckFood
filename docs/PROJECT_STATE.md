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