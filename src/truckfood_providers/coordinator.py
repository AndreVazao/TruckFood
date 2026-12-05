"""Central coordination for provider selection, quota, breaker and retries."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Mapping

from .adapters import AdapterDispatcher, DispatchResult
from .circuit_breaker import CircuitBreaker
from .quota import QuotaManager
from .registry import SelectionDecision
from .resilience import OperationRetryPolicy, ResilienceExecutor


@dataclass(frozen=True)
class CoordinatorResult:
    dispatch: DispatchResult
    attempts: int
    quota_reservation_id: str | None
    quota_state: str
    provider_invocation_attempted: bool


class ProviderExecutionCoordinator:
    """Fail-closed in-process coordinator; quota/breaker remain local components.

    Adapter usage is accepted only through the dedicated typed result field.
    Every invocation across retries must report a valid measurement; otherwise
    settlement falls back to the full reservation.
    """

    def __init__(
        self,
        *,
        dispatcher: AdapterDispatcher,
        resilience: ResilienceExecutor,
        circuit_breaker: CircuitBreaker,
        quota_manager: QuotaManager | None = None,
    ) -> None:
        self.dispatcher = dispatcher
        self.resilience = resilience
        self.circuit_breaker = circuit_breaker
        self.quota_manager = quota_manager

    def execute(
        self,
        decision: SelectionDecision,
        *,
        operation: str,
        payload: Mapping[str, Any],
        deadline_seconds: float,
        retry_policy: OperationRetryPolicy | None = None,
        quota_units: int = 1,
        reservation_id: str | None = None,
    ) -> CoordinatorResult:
        selected = getattr(decision, "selected_entry", None)
        if not getattr(decision, "selected", False) or not isinstance(selected, Mapping):
            return self._invalid("provider_selection_invalid")
        provider_id = selected.get("provider_id")
        if not isinstance(provider_id, str) or not provider_id.strip():
            return self._invalid("selected_provider_identity_invalid")
        if not isinstance(operation, str) or not operation.strip() or not isinstance(payload, Mapping):
            return self._invalid("execution_request_invalid")

        reservation = None
        if self.quota_manager is not None:
            if not isinstance(reservation_id, str) or not reservation_id.strip():
                return self._invalid("quota_reservation_id_required")
            try:
                reservation = self.quota_manager.reserve(
                    provider_id, operation, units=quota_units, reservation_id=reservation_id
                )
            except Exception:
                return CoordinatorResult(
                    DispatchResult(outcome="unavailable", error_code="quota_admission_denied",
                                  metadata={"provider_invoked": False}),
                    0, reservation_id, "denied", False,
                )

        invocation_attempted = False
        reported_usage_units = 0
        usage_measurement_complete = True

        def attempt(_context: Any) -> DispatchResult:
            nonlocal invocation_attempted, reported_usage_units, usage_measurement_complete

            def call_dispatch() -> DispatchResult:
                nonlocal invocation_attempted, reported_usage_units, usage_measurement_complete
                result = self.dispatcher.dispatch(decision, operation=operation, payload=payload)
                entered = result.metadata.get("provider_invoked") is True
                if entered:
                    invocation_attempted = True
                    units = result.usage_units
                    if (
                        isinstance(units, bool)
                        or (units is not None and (not isinstance(units, int) or units < 0))
                    ):
                        usage_measurement_complete = False
                    elif units is None:
                        usage_measurement_complete = False
                    elif usage_measurement_complete:
                        reported_usage_units += units
                return result

            return self.circuit_breaker.execute(provider_id, operation, call_dispatch)

        try:
            result = self.resilience.execute(
                attempt, deadline_seconds=deadline_seconds,
                operation_policy=retry_policy or OperationRetryPolicy(),
            )
            dispatch = result.dispatch
            attempts = result.attempts
        except Exception:
            dispatch = DispatchResult(outcome="invalid", error_code="coordinator_execution_invalid")
            attempts = 0

        quota_state = "not_configured"
        if reservation is not None:
            try:
                if invocation_attempted:
                    # Only a complete measurement across every invocation may replace
                    # the conservative reservation amount. Unknown attempts poison the sum.
                    actual_units = reported_usage_units if usage_measurement_complete else reservation.units
                    self.quota_manager.reconcile(
                        reservation.reservation_id,
                        evidence_source="coordinator_dispatch_boundary",
                        evidence_reference=reservation.reservation_id,
                        invocation_confirmed=True,
                        actual_units=actual_units,
                    )
                    quota_state = (
                        "settled_reported_usage"
                        if usage_measurement_complete
                        else "settled_conservatively"
                    )
                else:
                    self.quota_manager.reconcile(
                        reservation.reservation_id,
                        evidence_source="coordinator_dispatch_boundary",
                        evidence_reference=reservation.reservation_id,
                        invocation_confirmed=False,
                        confirmed_no_usage=True,
                    )
                    quota_state = "released_confirmed_no_invocation"
            except Exception:
                quota_state = "reconciliation_required"
                metadata = dict(dispatch.metadata)
                metadata["quota_reconciliation_required"] = True
                dispatch = DispatchResult(
                    outcome=dispatch.outcome, data=dispatch.data, error_code=dispatch.error_code,
                    retryable=dispatch.retryable, adapter_id=dispatch.adapter_id,
                    metadata=metadata, usage_units=dispatch.usage_units,
                )

        metadata = dict(dispatch.metadata)
        metadata.update({
            "coordinator_attempts": attempts,
            "provider_invocation_attempted": invocation_attempted,
            "quota_state": quota_state,
            "usage_reported": invocation_attempted and usage_measurement_complete,
            "usage_units": reported_usage_units if invocation_attempted and usage_measurement_complete else None,
            "usage_settlement": (
                "reported" if invocation_attempted and usage_measurement_complete
                else "conservative" if invocation_attempted else "not_invoked"
            ),
        })
        dispatch = DispatchResult(
            outcome=dispatch.outcome, data=dispatch.data, error_code=dispatch.error_code,
            retryable=dispatch.retryable, adapter_id=dispatch.adapter_id,
            metadata=metadata, usage_units=dispatch.usage_units,
        )
        return CoordinatorResult(dispatch, attempts, reservation.reservation_id if reservation else None,
                                quota_state, invocation_attempted)

    @staticmethod
    def _invalid(code: str) -> CoordinatorResult:
        return CoordinatorResult(
            DispatchResult(outcome="invalid", error_code=code, metadata={"provider_invoked": False}),
            0, None, "not_reserved", False,
        )
