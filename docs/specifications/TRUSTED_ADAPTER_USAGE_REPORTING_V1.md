# Trusted Adapter Usage Reporting Contract v1

**Status:** Proposed contract — synthetic implementation gate  
**Scope:** Provider-neutral, in-process adapter result accounting  
**Version:** 1.0.0

## 1. Purpose

Define a narrow, typed channel through which explicitly registered trusted application adapters may report provider-neutral quota units actually consumed. This contract does not treat arbitrary result metadata, provider response bodies, logs, or caller payloads as usage evidence.

## 2. Trust boundary

- Only an adapter instance explicitly registered by trusted application code may supply usage reporting.
- Usage is a dedicated typed result field, never a key inside `metadata`.
- Registry manifests and provider-controlled response data cannot enable, override, or manufacture usage values.
- The dispatcher is responsible for validating the dedicated field before forwarding it.
- A malformed adapter result or adapter exception means invocation may have occurred but usage is unknown; quota must not be released or partially settled.
- The adapter's report is trusted application-level evidence, not cryptographic proof from a provider. Provider-specific adapters must document how they derive it before production use.

## 3. Typed value

The proposed adapter result field is `usage_units: int | None`.

- `None` means usage was not reliably measured.
- A value must be an integer greater than or equal to zero.
- Python booleans are invalid even though `bool` subclasses `int`.
- Negative values, floats, strings, booleans and arbitrary objects are invalid.
- Zero is a valid explicit measurement and is distinct from missing usage.
- The dispatcher forwards the validated value through a dedicated `DispatchResult.usage_units` field. It must not infer it from metadata.

## 4. Retry aggregation

The coordinator observes every dispatch attempt, not only the final result.

- Sum usage from every invocation-confirmed attempt that reports a valid value.
- A retry that did not enter the adapter contributes no usage.
- If any invocation-confirmed attempt has missing, malformed, or otherwise unknown usage, the aggregate is unknown.
- Never use only the final attempt's usage: earlier attempts may already have incurred provider work.
- Deadline expiry, adapter exceptions, invalid adapter return values, and cancellation do not prove zero usage.
- Do not retry merely to obtain usage evidence.

## 5. Quota settlement rules

For an active reservation:

1. No adapter invocation across the execution: reconcile confirmed no usage and release.
2. One or more adapter invocations and every invocation reports valid usage: reconcile the sum, including zero and values above the reservation.
3. Any invocation with unknown or invalid usage: settle conservatively at the full reserved amount and mark the result as conservative/unknown; never combine partial known usage with an unknown attempt.
4. Usage above the reservation is passed to the quota manager unchanged so its overrun accounting remains visible.
5. Reconciliation remains idempotent and uses stable bounded evidence identifying the coordinator execution and accounting outcome.

The conservative fallback is intentionally not an assertion that actual usage equalled the reservation. It is an accounting safety bound until durable provider evidence becomes available.

## 6. Safe result metadata

The public result may expose whether usage was reported, aggregate units when known, and whether settlement was conservative. It must not expose credentials, provider response bodies, raw evidence secrets, or arbitrary adapter metadata as trusted usage evidence.

## 7. Required synthetic verification matrix

- Valid positive usage and explicit zero usage.
- Missing usage on a successful invocation.
- Boolean, negative, float, string and object usage rejected.
- Metadata containing a forged `usage_units` is ignored.
- Adapter exception after entry causes conservative settlement.
- Invalid adapter return after entry causes conservative settlement.
- Two retry attempts with valid usage aggregate both attempts.
- First attempt valid, second attempt unknown: full reservation fallback, not partial sum.
- First attempt unknown, second attempt valid: full reservation fallback.
- Retry rejected before adapter entry contributes no usage.
- Deadline after an invocation preserves invocation/unknown accounting.
- Aggregate above reservation remains an overrun.
- Repeated coordinator evidence is idempotent.
- No invocation releases reservation.
- No live provider, credentials, network calls, billing or deployment in tests.

## 8. Production boundary

The current quota manager and coordinator are process-local. This contract does not add durable evidence, multi-worker enforcement, provider-specific billing semantics, or guarantees of exactly-once execution. A provider adapter must not claim measured usage unless its source and mapping are documented and tested. Until then, conservative reservation settlement remains mandatory.
