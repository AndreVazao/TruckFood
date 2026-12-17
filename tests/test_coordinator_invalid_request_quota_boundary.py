"""Invalid execution requests must fail before quota admission."""
import unittest

from truckfood_providers.adapters import AdapterDispatcher
from truckfood_providers.circuit_breaker import CircuitBreaker
from truckfood_providers.coordinator import ProviderExecutionCoordinator
from truckfood_providers.quota import QuotaManager, QuotaPolicy
from truckfood_providers.resilience import ResilienceExecutor, RetryPolicy


class InvalidRequestQuotaBoundaryTests(unittest.TestCase):
    def make_coordinator(self):
        class NeverInvokedAdapter:
            def __init__(self):
                self.calls = 0

            def execute(self, operation, payload):
                self.calls += 1
                raise AssertionError("invalid request must not invoke adapter")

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

        class SelectedDecision:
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

        return coordinator, quota, adapter, SelectedDecision()

    def test_invalid_operation_and_payload_fail_before_reservation(self):
        cases = (
            ("empty-operation", "", {}),
            ("non-mapping-payload", "lookup", []),
        )
        for reservation_id, operation, payload in cases:
            with self.subTest(reservation_id=reservation_id):
                coordinator, quota, adapter, decision = self.make_coordinator()
                result = coordinator.execute(
                    decision,
                    operation=operation,
                    payload=payload,
                    deadline_seconds=1,
                    quota_units=4,
                    reservation_id=reservation_id,
                )

                self.assertEqual(result.dispatch.error_code, "execution_request_invalid")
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
