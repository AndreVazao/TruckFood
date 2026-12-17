"""Deadline/quota accounting regressions with synthetic adapters only."""
import unittest

from truckfood_providers.adapters import AdapterDispatcher, AdapterResult
from truckfood_providers.circuit_breaker import CircuitBreaker
from truckfood_providers.coordinator import ProviderExecutionCoordinator
from truckfood_providers.quota import QuotaManager, QuotaPolicy
from truckfood_providers.resilience import ResilienceExecutor, RetryPolicy


class FakeClock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


class DeadlineQuotaAccountingTests(unittest.TestCase):
    def test_deadline_after_adapter_entry_keeps_full_reservation_fallback(self):
        clock = FakeClock()

        class SlowUnknownUsageAdapter:
            def execute(self, operation, payload):
                # Simulate a synchronous adapter returning only after the deadline.
                clock.now = 2.0
                return AdapterResult(outcome="success", usage_units=None)

        dispatcher = AdapterDispatcher()
        dispatcher.register(
            adapter_id="fake-adapter",
            adapter_version="1",
            operations={"lookup"},
            instance=SlowUnknownUsageAdapter(),
        )
        quota = QuotaManager({
            ("fake", "lookup"): QuotaPolicy(max_units=5),
        })
        coordinator = ProviderExecutionCoordinator(
            dispatcher=dispatcher,
            resilience=ResilienceExecutor(
                RetryPolicy(max_attempts=1, base_delay_seconds=0, max_delay_seconds=0),
                clock=clock,
                sleeper=lambda _: None,
                random_value=lambda: 0,
            ),
            circuit_breaker=CircuitBreaker(),
            quota_manager=quota,
        )

        class Decision:
            selected = True
            selected_entry = {
                "provider_id": "fake",
                "adapter_id": "fake-adapter",
                "adapter_version": "1",
            }
            capability_declaration = {
                "operations": [{"operation": "lookup", "support_state": "supported"}],
            }

        result = coordinator.execute(
            Decision(),
            operation="lookup",
            payload={},
            deadline_seconds=1,
            quota_units=4,
            reservation_id="deadline-after-entry",
        )

        self.assertEqual(result.dispatch.error_code, "execution_deadline_exceeded")
        self.assertTrue(result.provider_invocation_attempted)
        self.assertEqual(result.quota_state, "settled_conservatively")
        self.assertFalse(result.dispatch.metadata["usage_reported"])
        self.assertIsNone(result.dispatch.metadata["usage_units"])
        self.assertTrue(result.dispatch.metadata["provider_invocation_attempted"])

        snapshot = quota.snapshot("fake", "lookup")
        self.assertEqual(snapshot.consumed_units, 4)
        self.assertEqual(snapshot.reserved_units, 0)


if __name__ == "__main__":
    unittest.main()
