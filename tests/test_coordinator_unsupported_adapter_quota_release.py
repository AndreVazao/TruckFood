"""Quota release when the selected adapter cannot implement the operation."""
import unittest

from truckfood_providers.adapters import AdapterDispatcher
from truckfood_providers.circuit_breaker import CircuitBreaker
from truckfood_providers.coordinator import ProviderExecutionCoordinator
from truckfood_providers.quota import QuotaManager, QuotaPolicy
from truckfood_providers.resilience import ResilienceExecutor, RetryPolicy


class UnsupportedAdapterQuotaReleaseTests(unittest.TestCase):
    def test_unimplemented_adapter_operation_releases_reservation(self):
        class MustNotRunAdapter:
            def __init__(self):
                self.calls = 0

            def execute(self, operation, payload):
                self.calls += 1
                raise AssertionError("adapter must not be entered")

        adapter = MustNotRunAdapter()
        dispatcher = AdapterDispatcher()
        dispatcher.register(
            adapter_id="fake-adapter",
            adapter_version="1",
            operations={"other"},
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

        class Decision:
            selected = True
            selected_entry = {
                "provider_id": "fake",
                "adapter_id": "fake-adapter",
                "adapter_version": "1",
            }
            capability_declaration = {
                "operations": [
                    {"operation": "lookup", "support_state": "supported"},
                ],
            }

        result = coordinator.execute(
            Decision(),
            operation="lookup",
            payload={},
            deadline_seconds=1,
            quota_units=4,
            reservation_id="unsupported-adapter-operation",
        )

        self.assertEqual(
            result.dispatch.error_code,
            "operation_not_implemented_by_adapter",
        )
        self.assertEqual(result.attempts, 1)
        self.assertEqual(adapter.calls, 0)
        self.assertFalse(result.provider_invocation_attempted)
        self.assertEqual(result.quota_state, "released_confirmed_no_invocation")
        self.assertFalse(result.dispatch.metadata["usage_reported"])
        self.assertEqual(result.dispatch.metadata["usage_settlement"], "not_invoked")

        snapshot = quota.snapshot("fake", "lookup")
        self.assertEqual(snapshot.consumed_units, 0)
        self.assertEqual(snapshot.reserved_units, 0)
        self.assertEqual(snapshot.overrun_units, 0)


if __name__ == "__main__":
    unittest.main()
