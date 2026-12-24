import threading
import unittest

from truckfood_providers.quota import (
    QuotaManager, QuotaPolicy, QuotaReservationConflict, QuotaReservationNotFound,
)


class Clock:
    def __init__(self):
        self.value = 0.0

    def now(self):
        return self.value

    def advance(self, seconds):
        self.value += seconds


class QuotaReconciliationTests(unittest.TestCase):
    def setUp(self):
        self.clock = Clock()
        self.manager = QuotaManager(
            {("provider-a", "geocode"): QuotaPolicy(
                max_units=10, window_seconds=60, reservation_ttl_seconds=5
            )},
            clock=self.clock.now,
        )

    def reserve(self, rid="r1", units=3):
        return self.manager.reserve("provider-a", "geocode", units=units,
                                   reservation_id=rid)

    def reconcile(self, rid="r1", **kwargs):
        return self.manager.reconcile(
            rid, evidence_source="test-fixture", evidence_reference="evidence-1",
            **kwargs,
        )

    def test_confirmed_no_invocation_releases_only_with_evidence(self):
        self.reserve()
        snap = self.reconcile(invocation_confirmed=False, confirmed_no_usage=True)
        self.assertEqual(snap.reserved_units, 0)
        self.assertEqual(snap.consumed_units, 0)
        self.assertEqual(snap.remaining_units, 10)

    def test_actual_usage_less_than_reserved_settles_and_releases_difference(self):
        self.reserve()
        snap = self.reconcile(invocation_confirmed=True, actual_units=2)
        self.assertEqual(snap.consumed_units, 2)
        self.assertEqual(snap.reserved_units, 0)
        self.assertEqual(snap.remaining_units, 8)
        self.assertEqual(snap.overrun_units, 0)

    def test_zero_actual_usage_after_invocation_is_settlement_not_release(self):
        self.reserve()
        snap = self.reconcile(invocation_confirmed=True, actual_units=0)
        self.assertEqual(snap.consumed_units, 0)
        self.assertEqual(snap.reserved_units, 0)
        self.assertEqual(snap.remaining_units, 10)

    def test_usage_over_reservation_records_overrun(self):
        self.reserve(units=2)
        snap = self.reconcile(invocation_confirmed=True, actual_units=5)
        self.assertEqual(snap.consumed_units, 5)
        self.assertEqual(snap.overrun_units, 3)
        self.assertEqual(snap.reserved_units, 0)
        self.assertEqual(snap.remaining_units, 5)

    def test_exact_terminal_evidence_is_idempotent(self):
        self.reserve()
        first = self.reconcile(invocation_confirmed=True, actual_units=2)
        second = self.reconcile(invocation_confirmed=True, actual_units=2)
        self.assertEqual(first, second)

    def test_conflicting_terminal_evidence_preserves_original(self):
        self.reserve()
        self.reconcile(invocation_confirmed=True, actual_units=2)
        with self.assertRaises(QuotaReservationConflict):
            self.manager.reconcile(
                "r1", evidence_source="test-fixture", evidence_reference="different",
                invocation_confirmed=True, actual_units=1,
            )
        snap = self.manager.snapshot("provider-a", "geocode")
        self.assertEqual(snap.consumed_units, 2)

    def test_expiry_does_not_release_without_evidence(self):
        self.reserve(units=4)
        self.clock.advance(6)
        snap = self.manager.snapshot("provider-a", "geocode")
        self.assertEqual(snap.reserved_units, 4)
        self.assertEqual(snap.remaining_units, 6)
        self.reconcile(invocation_confirmed=True, actual_units=1)
        self.assertEqual(self.manager.snapshot("provider-a", "geocode").reserved_units, 0)

    def test_invalid_or_incomplete_evidence_rejected(self):
        self.reserve()
        invalid = (
            {"invocation_confirmed": False, "confirmed_no_usage": False},
            {"invocation_confirmed": True, "actual_units": None},
            {"invocation_confirmed": True, "actual_units": -1},
            {"invocation_confirmed": True, "actual_units": True},
            {"invocation_confirmed": True, "actual_units": 0, "confirmed_no_usage": True},
        )
        for evidence in invalid:
            with self.subTest(evidence=evidence), self.assertRaises(ValueError):
                self.reconcile(**evidence)
        self.assertEqual(self.manager.snapshot("provider-a", "geocode").reserved_units, 3)

    def test_secret_like_or_unbounded_evidence_fields_rejected(self):
        self.reserve()
        for source, reference in (("", "ref"), ("source", ""), ("x" * 257, "ref"),
                                  ("source", "y" * 257)):
            with self.subTest(source_len=len(source), ref_len=len(reference)), self.assertRaises(ValueError):
                self.manager.reconcile(
                    "r1", evidence_source=source, evidence_reference=reference,
                    invocation_confirmed=True, actual_units=1,
                )

    def test_unknown_reservation_rejected(self):
        with self.assertRaises(QuotaReservationNotFound):
            self.reconcile("missing", invocation_confirmed=True, actual_units=1)

    def test_concurrent_repeated_same_evidence_is_idempotent(self):
        self.reserve()
        barrier = threading.Barrier(8)
        snapshots = []
        errors = []

        def worker():
            barrier.wait()
            try:
                snapshots.append(self.reconcile(invocation_confirmed=True, actual_units=2))
            except Exception as exc:  # captured for assertion in the main thread
                errors.append(exc)

        threads = [threading.Thread(target=worker) for _ in range(8)]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(2)
        self.assertTrue(all(not thread.is_alive() for thread in threads))
        self.assertEqual(errors, [])
        self.assertEqual(len(snapshots), 8)
        self.assertTrue(all(snapshot == snapshots[0] for snapshot in snapshots))
        self.assertEqual(self.manager.snapshot("provider-a", "geocode").consumed_units, 2)


if __name__ == "__main__":
    unittest.main()
