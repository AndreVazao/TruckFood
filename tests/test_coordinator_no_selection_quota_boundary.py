"""Quota boundary when provider selection produces no candidate."""
import unittest

from truckfood_providers.adapters import AdapterDispatcher
from truckfood_providers.circuit_breaker import CircuitBreaker
from truckfood_providers.coordinator import ProviderExecutionCoordinator
from truckfood_providers.quota import QuotaManager, QuotaPolicy
from truckfood_providers.resilience import ResilienceExecutor, RetryPolicy


class NoSelectionQuotaBoundaryTests(unittest.TestCase):
    def test_no_selected_provider_does_not_reserve_or_consume_quota(self):
        class NeverInvokedAdapter:
            def __init__(self):
                self.calls = 0

            def execute(self, operation, payload):
                self.calls += 1
                raise AssertionError("adapter must not be invoked without selection")

        adapter = NeverInvokedAdapter()
        dispatcher = AdapterDispatcher()
        dispatcher.register(
            adapter_id="fake-adapter",
            adapter_version="1",
            operations={"lookup"},
            instance=adapter,
        )
        quota = QuotaManager({
            ("fake", "lookup"): QuotaPolicy(max_units=5),
        })
        coordinator = ProviderExecutionCoordinator(
            dispatcher=dispatcher,
            resilience=ResilienceExecutor(
                RetryPolicy(max_attempts=1),
                sleeper=lambda _: None,
                random_value=lambda: 0.0,
            ),
            circuit_breaker=CircuitBreaker(),
            quota_manager=quota,
        )

        class NoSelection:
            selected = False
            selected_entry = None
            capability_declaration = None

        result = coordinator.execute(
            NoSelection(),
            operation="lookup",
            payload={},
            deadline_seconds=1,
            quota_units=4,
            reservation_id="no-provider-selected",
        )

        self.assertEqual(result.dispatch.error_code, "provider_selection_invalid")
        self.assertEqual(result.attempts, 0)
        self.assertFalse(result.provider_invocation_attempted)
        self.assertEqual(result.quota_state, "not_reserved")
        self.assertIsNone(result.quota_reservation_id)
        self.assertEqual(adapter.calls, 0)

        snapshot = quota.snapshot("fake", "lookup")
        self.assertEqual(snapshot.consumed_units, 0)
        self.assertEqual(snapshot.reserved_units, 0)
        self.assertEqual(snapshot.overrun_units, 0)


if __name__ == "__main__":
    unittest.main()
