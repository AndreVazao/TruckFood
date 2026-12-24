"""Coordinator smoke/regression tests with synthetic adapters only."""
import unittest
from unittest.mock import Mock

from truckfood_providers.adapters import AdapterDispatcher, AdapterResult
from truckfood_providers.circuit_breaker import CircuitBreaker
from truckfood_providers.coordinator import ProviderExecutionCoordinator
from truckfood_providers.resilience import ResilienceExecutor, RetryPolicy
from truckfood_providers.quota import QuotaManager, QuotaPolicy


class FakeAdapter:
    def __init__(self, outcome="success", retryable=False):
        self.calls = 0
        self.outcome = outcome
        self.retryable = retryable

    def execute(self, operation, payload):
        self.calls += 1
        if self.outcome in {"success", "empty", "partial"}:
            return AdapterResult(outcome=self.outcome, data={"fixture": True})
        return AdapterResult(outcome=self.outcome, error_code="synthetic_error", retryable=self.retryable)


class Decision:
    selected = True
    reason = "synthetic"
    selected_entry = {"provider_id": "fake", "adapter_id": "fake-adapter", "adapter_version": "1"}
    capability_declaration = {"operations": [{"operation": "lookup", "support_state": "supported"}]}


class CoordinatorTests(unittest.TestCase):
    def make_coordinator(self, adapter, quota=True):
        dispatcher = AdapterDispatcher()
        dispatcher.register(adapter_id="fake-adapter", adapter_version="1",
                           operations={"lookup"}, instance=adapter)
        q = QuotaManager({("fake", "lookup"): QuotaPolicy(max_units=5)}) if quota else None
        coordinator = ProviderExecutionCoordinator(
            dispatcher=dispatcher, resilience=ResilienceExecutor(
                RetryPolicy(max_attempts=2, base_delay_seconds=0, max_delay_seconds=0),
                sleeper=lambda _: None, random_value=lambda: 0,
            ), circuit_breaker=CircuitBreaker(), quota_manager=q,
        )
        return coordinator, q

    def test_quota_reserved_before_dispatch_and_settled_conservatively(self):
        adapter = FakeAdapter()
        coordinator, quota = self.make_coordinator(adapter)
        result = coordinator.execute(Decision(), operation="lookup", payload={},
                                    deadline_seconds=1, reservation_id="r-1")
        self.assertEqual(result.dispatch.outcome, "success")
        self.assertEqual(result.quota_state, "settled_conservatively")
        self.assertEqual(adapter.calls, 1)
        snap = quota.snapshot("fake", "lookup")
        self.assertEqual(snap.consumed_units, 1)
        self.assertEqual(snap.reserved_units, 0)
        repeated = quota.reconcile(
            "r-1", evidence_source="coordinator_dispatch_boundary",
            evidence_reference="r-1", invocation_confirmed=True, actual_units=1,
        )
        self.assertEqual(repeated.consumed_units, snap.consumed_units)
        self.assertEqual(repeated.reserved_units, snap.reserved_units)
        self.assertEqual(repeated.overrun_units, snap.overrun_units)

    def test_requires_reservation_id_when_quota_enabled(self):
        adapter = FakeAdapter()
        coordinator, quota = self.make_coordinator(adapter)
        result = coordinator.execute(Decision(), operation="lookup", payload={},
                                    deadline_seconds=1)
        self.assertEqual(result.dispatch.error_code, "quota_reservation_id_required")
        self.assertEqual(adapter.calls, 0)

    def test_malformed_selection_fails_before_invocation(self):
        adapter = FakeAdapter()
        coordinator, _ = self.make_coordinator(adapter, quota=False)
        result = coordinator.execute(Decision(), operation="lookup", payload={},
                                    deadline_seconds=1)
        self.assertEqual(result.dispatch.outcome, "success")
        bad = Mock(selected=True, selected_entry="bad")
        rejected = coordinator.execute(bad, operation="lookup", payload={}, deadline_seconds=1)
        self.assertEqual(rejected.dispatch.outcome, "invalid")
        self.assertEqual(adapter.calls, 1)

    def test_quota_released_when_no_registered_adapter_is_invoked(self):
        adapter = FakeAdapter()
        dispatcher = AdapterDispatcher()
        coordinator = ProviderExecutionCoordinator(
            dispatcher=dispatcher,
            resilience=ResilienceExecutor(),
            circuit_breaker=CircuitBreaker(),
            quota_manager=QuotaManager({("fake", "lookup"): QuotaPolicy(max_units=5)}),
        )
        result = coordinator.execute(
            Decision(), operation="lookup", payload={}, deadline_seconds=1,
            reservation_id="not-invoked",
        )
        self.assertEqual(result.dispatch.error_code, "trusted_adapter_not_registered")
        self.assertFalse(result.provider_invocation_attempted)
        self.assertEqual(result.quota_state, "released_confirmed_no_invocation")
        snap = coordinator.quota_manager.snapshot("fake", "lookup")
        self.assertEqual(snap.consumed_units, 0)
        self.assertEqual(snap.reserved_units, 0)
        self.assertEqual(adapter.calls, 0)
        repeated = coordinator.quota_manager.reconcile(
            "not-invoked", evidence_source="coordinator_dispatch_boundary",
            evidence_reference="not-invoked", invocation_confirmed=False,
            confirmed_no_usage=True,
        )
        self.assertEqual(repeated.consumed_units, snap.consumed_units)
        self.assertEqual(repeated.reserved_units, snap.reserved_units)
        self.assertEqual(repeated.overrun_units, snap.overrun_units)

    def test_quota_missing_policy_fails_closed(self):
        adapter = FakeAdapter()
        dispatcher = AdapterDispatcher()
        dispatcher.register(adapter_id="fake-adapter", adapter_version="1",
                            operations={"lookup"}, instance=adapter)
        coordinator = ProviderExecutionCoordinator(
            dispatcher=dispatcher, resilience=ResilienceExecutor(),
            circuit_breaker=CircuitBreaker(),
            quota_manager=QuotaManager({("other", "lookup"): QuotaPolicy(max_units=1)}),
        )
        result = coordinator.execute(Decision(), operation="lookup", payload={},
                                    deadline_seconds=1, reservation_id="missing")
        self.assertEqual(result.dispatch.error_code, "quota_admission_denied")
        self.assertEqual(adapter.calls, 0)



    def test_adapter_usage_is_typed_and_rejects_invalid_values(self):
        for value in (True, False, -1, 1.5, "2", object()):
            with self.subTest(value=repr(value)):
                with self.assertRaises(ValueError):
                    AdapterResult(outcome="success", usage_units=value)
        self.assertEqual(AdapterResult(outcome="success", usage_units=0).usage_units, 0)

    def test_reported_usage_is_settled_and_overrun_is_preserved(self):
        class UsageAdapter:
            def execute(self, operation, payload):
                return AdapterResult(outcome="success", usage_units=4,
                                     metadata={"usage_units": 999})
        coordinator, quota = self.make_coordinator(UsageAdapter())
        result = coordinator.execute(Decision(), operation="lookup", payload={},
                                    deadline_seconds=1, quota_units=1, reservation_id="usage-overrun")
        self.assertEqual(result.quota_state, "settled_reported_usage")
        self.assertEqual(result.dispatch.metadata["usage_units"], 4)
        self.assertTrue(result.dispatch.metadata["usage_reported"])
        snap = quota.snapshot("fake", "lookup")
        self.assertEqual(snap.consumed_units, 4)
        self.assertEqual(snap.overrun_units, 3)

    def test_explicit_zero_usage_is_not_unknown(self):
        class ZeroAdapter:
            def execute(self, operation, payload):
                return AdapterResult(outcome="success", usage_units=0)
        coordinator, quota = self.make_coordinator(ZeroAdapter())
        result = coordinator.execute(Decision(), operation="lookup", payload={},
                                    deadline_seconds=1, reservation_id="zero-usage")
        self.assertEqual(result.quota_state, "settled_reported_usage")
        self.assertEqual(result.dispatch.metadata["usage_units"], 0)
        self.assertEqual(quota.snapshot("fake", "lookup").consumed_units, 0)

    def test_retry_attempt_usage_is_aggregated(self):
        class RetryUsageAdapter:
            def __init__(self):
                self.values = iter([
                    AdapterResult(outcome="unavailable", error_code="temporary",
                                  retryable=True, usage_units=2),
                    AdapterResult(outcome="success", usage_units=3),
                ])
            def execute(self, operation, payload):
                return next(self.values)
        coordinator, quota = self.make_coordinator(RetryUsageAdapter())
        from truckfood_providers.resilience import OperationRetryPolicy, RetrySafety
        result = coordinator.execute(
            Decision(), operation="lookup", payload={}, deadline_seconds=1,
            retry_policy=OperationRetryPolicy(safety=RetrySafety.IDEMPOTENT),
            quota_units=1, reservation_id="retry-usage",
        )
        self.assertEqual(result.attempts, 2)
        self.assertEqual(result.dispatch.metadata["usage_units"], 5)
        self.assertEqual(result.quota_state, "settled_reported_usage")
        snap = quota.snapshot("fake", "lookup")
        self.assertEqual(snap.consumed_units, 5)
        self.assertEqual(snap.overrun_units, 4)

    def test_any_unknown_retry_attempt_forces_full_reservation_fallback(self):
        class RetryUnknownAdapter:
            def __init__(self):
                self.values = iter([
                    AdapterResult(outcome="unavailable", error_code="temporary",
                                  retryable=True, usage_units=2),
                    AdapterResult(outcome="success", usage_units=None),
                ])
            def execute(self, operation, payload):
                return next(self.values)
        coordinator, quota = self.make_coordinator(RetryUnknownAdapter())
        from truckfood_providers.resilience import OperationRetryPolicy, RetrySafety
        result = coordinator.execute(
            Decision(), operation="lookup", payload={}, deadline_seconds=1,
            retry_policy=OperationRetryPolicy(safety=RetrySafety.IDEMPOTENT),
            quota_units=4, reservation_id="retry-unknown",
        )
        self.assertEqual(result.attempts, 2)
        self.assertFalse(result.dispatch.metadata["usage_reported"])
        self.assertIsNone(result.dispatch.metadata["usage_units"])
        self.assertEqual(result.quota_state, "settled_conservatively")
        self.assertEqual(quota.snapshot("fake", "lookup").consumed_units, 4)


    def test_adapter_exception_forces_full_reservation_fallback(self):
        class RaisingAdapter:
            def execute(self, operation, payload):
                raise RuntimeError("synthetic private detail")
        coordinator, quota = self.make_coordinator(RaisingAdapter())
        result = coordinator.execute(
            Decision(), operation="lookup", payload={}, deadline_seconds=1,
            quota_units=3, reservation_id="adapter-exception",
        )
        self.assertEqual(result.dispatch.error_code, "adapter_execution_failed")
        self.assertTrue(result.provider_invocation_attempted)
        self.assertEqual(result.quota_state, "settled_conservatively")
        self.assertFalse(result.dispatch.metadata["usage_reported"])
        self.assertIsNone(result.dispatch.metadata["usage_units"])
        self.assertNotIn("synthetic private detail", repr(result.dispatch.metadata))
        snap = quota.snapshot("fake", "lookup")
        self.assertEqual(snap.consumed_units, 3)
        self.assertEqual(snap.reserved_units, 0)

    def test_malformed_adapter_result_forces_full_reservation_fallback(self):
        class MalformedAdapter:
            def execute(self, operation, payload):
                return {"outcome": "success", "usage_units": 0}
        coordinator, quota = self.make_coordinator(MalformedAdapter())
        result = coordinator.execute(
            Decision(), operation="lookup", payload={}, deadline_seconds=1,
            quota_units=2, reservation_id="malformed-adapter-result",
        )
        self.assertEqual(result.dispatch.error_code, "adapter_returned_invalid_result")
        self.assertTrue(result.provider_invocation_attempted)
        self.assertEqual(result.quota_state, "settled_conservatively")
        self.assertFalse(result.dispatch.metadata["usage_reported"])
        self.assertIsNone(result.dispatch.metadata["usage_units"])
        snap = quota.snapshot("fake", "lookup")
        self.assertEqual(snap.consumed_units, 2)
        self.assertEqual(snap.reserved_units, 0)


if __name__ == "__main__":
    unittest.main()
