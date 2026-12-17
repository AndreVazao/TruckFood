"""Deadline before a retry: preserve quota evidence from entered attempts."""
import unittest

from truckfood_providers.adapters import AdapterDispatcher, AdapterResult
from truckfood_providers.circuit_breaker import CircuitBreaker
from truckfood_providers.coordinator import ProviderExecutionCoordinator
from truckfood_providers.quota import QuotaManager, QuotaPolicy
from truckfood_providers.resilience import (
    OperationRetryPolicy,
    ResilienceExecutor,
    RetryPolicy,
    RetrySafety,
)


class FakeClock:
    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


class RetryDeadlineQuotaTests(unittest.TestCase):
    def test_deadline_before_next_retry_settles_only_confirmed_attempt_usage(self):
        clock = FakeClock()

        class OneAttemptAdapter:
            def __init__(self):
                self.calls = 0

            def execute(self, operation, payload):
                self.calls += 1
                return AdapterResult(
                    outcome="unavailable",
                    error_code="synthetic_transient",
                    retryable=True,
                    usage_units=2,
                )

        adapter = OneAttemptAdapter()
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

        def advance_to_deadline(_delay):
            clock.now = 1.0

        coordinator = ProviderExecutionCoordinator(
            dispatcher=dispatcher,
            resilience=ResilienceExecutor(
                RetryPolicy(
                    max_attempts=3,
                    base_delay_seconds=0.25,
                    max_delay_seconds=0.25,
                ),
                clock=clock,
                sleeper=advance_to_deadline,
                random_value=lambda: 1.0,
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
            retry_policy=OperationRetryPolicy(safety=RetrySafety.IDEMPOTENT),
            quota_units=4,
            reservation_id="deadline-before-retry",
        )

        self.assertEqual(result.dispatch.error_code, "execution_deadline_exceeded")
        self.assertEqual(result.attempts, 1)
        self.assertEqual(adapter.calls, 1)
        self.assertTrue(result.provider_invocation_attempted)
        self.assertEqual(result.quota_state, "settled_reported_usage")
        self.assertTrue(result.dispatch.metadata["usage_reported"])
        self.assertEqual(result.dispatch.metadata["usage_units"], 2)

        snapshot = quota.snapshot("fake", "lookup")
        self.assertEqual(snapshot.consumed_units, 2)
        self.assertEqual(snapshot.reserved_units, 0)
        self.assertEqual(snapshot.overrun_units, 0)


if __name__ == "__main__":
    unittest.main()
