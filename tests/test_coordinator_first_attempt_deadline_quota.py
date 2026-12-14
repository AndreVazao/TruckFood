"""Deadline before first attempt: release quota only when no adapter was entered."""
import unittest

from truckfood_providers.adapters import AdapterDispatcher
from truckfood_providers.circuit_breaker import CircuitBreaker
from truckfood_providers.coordinator import ProviderExecutionCoordinator
from truckfood_providers.quota import QuotaManager, QuotaPolicy
from truckfood_providers.resilience import ResilienceExecutor, RetryPolicy


class AdvancingClock:
    def __init__(self):
        self.values = iter((0.0, 2.0))

    def __call__(self):
        return next(self.values, 2.0)


class FirstAttemptDeadlineQuotaTests(unittest.TestCase):
    def test_expired_deadline_before_first_attempt_releases_reservation(self):
        class MustNotRunAdapter:
            def execute(self, operation, payload):
                raise AssertionError("adapter must not be entered")

        dispatcher = AdapterDispatcher()
        dispatcher.register(
            adapter_id="fake-adapter",
            adapter_version="1",
            operations={"lookup"},
            instance=MustNotRunAdapter(),
        )
        quota = QuotaManager({
            ("fake", "lookup"): QuotaPolicy(max_units=5),
        })
        coordinator = ProviderExecutionCoordinator(
            dispatcher=dispatcher,
            resilience=ResilienceExecutor(
                RetryPolicy(max_attempts=3),
                clock=AdvancingClock(),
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
                "operations": [{"operation": "lookup", "support_state": "supported"}],
            }

        result = coordinator.execute(
            Decision(),
            operation="lookup",
            payload={},
            deadline_seconds=1,
            quota_units=4,
            reservation_id="deadline-before-first-attempt",
        )

        self.assertEqual(result.dispatch.error_code, "execution_deadline_exceeded")
        self.assertEqual(result.attempts, 0)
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
