import unittest
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from learning_evidence.mastery import mastery_for
from learning_evidence.models import Attempt, Mastery


BASE = datetime(2026, 1, 1, tzinfo=timezone.utc)


class MasteryTests(unittest.TestCase):
    def _new_york(self):
        try:
            return ZoneInfo("America/New_York")
        except ZoneInfoNotFoundError:
            self.skipTest("Daylight-saving cases require the IANA timezone database")

    def test_future_attempts_cannot_establish_current_mastery(self):
        attempts = [
            Attempt("pointers", BASE + timedelta(days=1), correct=True),
            Attempt("pointers", BASE + timedelta(days=3), correct=True),
        ]
        self.assertEqual(mastery_for("pointers", attempts, now=BASE), Mastery.UNSEEN)
        self.assertEqual(
            mastery_for("pointers", attempts, now=BASE + timedelta(days=1)),
            Mastery.QUALIFIED,
        )

    def test_future_success_cannot_refresh_old_evidence(self):
        attempts = [
            Attempt("pointers", BASE, correct=True),
            Attempt("pointers", BASE + timedelta(days=2), correct=True),
            Attempt("pointers", BASE + timedelta(days=50), correct=True),
        ]
        self.assertEqual(
            mastery_for("pointers", attempts, now=BASE + timedelta(days=40)),
            Mastery.REFRESH_DUE,
        )

    def test_naive_evaluation_time_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "evaluation_time_must_be_timezone_aware"):
            mastery_for("pointers", [], now=datetime(2026, 1, 1))

    def test_repeated_local_hour_does_not_admit_a_future_attempt(self):
        zone = self._new_york()
        now = datetime(2026, 11, 1, 1, 30, tzinfo=zone, fold=0)
        future = datetime(2026, 11, 1, 1, 30, tzinfo=zone, fold=1)
        self.assertEqual(
            mastery_for("pointers", [Attempt("pointers", future, True)], now=now),
            Mastery.UNSEEN,
        )

    def test_spacing_counts_elapsed_time_across_clock_changes(self):
        zone = self._new_york()
        cases = [
            (
                datetime(2026, 11, 1, 1, 30, tzinfo=zone, fold=0),
                datetime(2026, 11, 1, 1, 30, tzinfo=zone, fold=1),
                timedelta(hours=1),
                Mastery.DURABLE,
            ),
            (
                datetime(2026, 3, 8, 1, 30, tzinfo=zone),
                datetime(2026, 3, 8, 3, 30, tzinfo=zone),
                timedelta(minutes=90),
                Mastery.QUALIFIED,
            ),
        ]
        for earlier, later, spacing, expected in cases:
            with self.subTest(earlier=earlier, later=later):
                # Reversed input also exercises chronological ordering.
                attempts = [Attempt("pointers", later, True), Attempt("pointers", earlier, True)]
                self.assertEqual(
                    mastery_for("pointers", attempts, now=later, min_spacing=spacing),
                    expected,
                )

    def test_latest_success_uses_instant_order_during_repeated_hour(self):
        zone = self._new_york()
        earlier = datetime(2026, 11, 1, 1, 45, tzinfo=zone, fold=0)
        later = datetime(2026, 11, 1, 1, 15, tzinfo=zone, fold=1)
        now = datetime(2026, 11, 1, 2, 0, tzinfo=zone)
        attempts = [Attempt("pointers", later, True), Attempt("pointers", earlier, True)]
        self.assertEqual(
            mastery_for(
                "pointers", attempts, now=now, min_independent_successes=1,
                refresh_after=timedelta(hours=1),
            ),
            Mastery.DURABLE,
        )

    def test_recency_counts_elapsed_time_during_repeated_hour(self):
        zone = self._new_york()
        earlier = datetime(2026, 11, 1, 1, 30, tzinfo=zone, fold=0)
        now = datetime(2026, 11, 1, 1, 30, tzinfo=zone, fold=1)
        self.assertEqual(
            mastery_for(
                "pointers", [Attempt("pointers", earlier, True)], now=now,
                min_independent_successes=1, refresh_after=timedelta(minutes=45),
            ),
            Mastery.REFRESH_DUE,
        )

    def test_one_success_is_not_durable(self):
        self.assertEqual(
            mastery_for("pointers", [Attempt("pointers", BASE, correct=True)], now=BASE),
            Mastery.QUALIFIED,
        )

    def test_spacing_matters(self):
        attempts = [
            Attempt("pointers", BASE, correct=True),
            Attempt("pointers", BASE + timedelta(hours=2), correct=True),
        ]
        self.assertEqual(
            mastery_for("pointers", attempts, now=BASE + timedelta(hours=2)),
            Mastery.QUALIFIED,
        )

    def test_spaced_successes_become_durable(self):
        attempts = [
            Attempt("pointers", BASE, correct=True),
            Attempt("pointers", BASE + timedelta(days=2), correct=True),
        ]
        self.assertEqual(
            mastery_for("pointers", attempts, now=BASE + timedelta(days=3)),
            Mastery.DURABLE,
        )

    def test_configured_three_successes_require_spacing_between_counted_successes(self):
        attempts = [
            Attempt("pointers", BASE, correct=True),
            Attempt("pointers", BASE + timedelta(hours=2), correct=True),
            Attempt("pointers", BASE + timedelta(days=2), correct=True),
        ]
        self.assertEqual(
            mastery_for(
                "pointers",
                attempts,
                now=BASE + timedelta(days=3),
                min_independent_successes=3,
                min_spacing=timedelta(days=1),
            ),
            Mastery.QUALIFIED,
        )

    def test_configured_three_spaced_successes_become_durable(self):
        attempts = [
            Attempt("pointers", BASE, correct=True),
            Attempt("pointers", BASE + timedelta(days=1), correct=True),
            Attempt("pointers", BASE + timedelta(days=2), correct=True),
        ]
        self.assertEqual(
            mastery_for(
                "pointers",
                attempts,
                now=BASE + timedelta(days=3),
                min_independent_successes=3,
                min_spacing=timedelta(days=1),
            ),
            Mastery.DURABLE,
        )

    def test_invalid_thresholds_are_rejected(self):
        attempts = [Attempt("pointers", BASE, correct=True)]

        with self.assertRaisesRegex(ValueError, "min_independent_successes"):
            mastery_for("pointers", attempts, min_independent_successes=0)

        with self.assertRaisesRegex(ValueError, "min_spacing"):
            mastery_for("pointers", attempts, min_spacing=timedelta(seconds=-1))

        with self.assertRaisesRegex(ValueError, "refresh_after"):
            mastery_for("pointers", attempts, refresh_after=timedelta(seconds=-1))

    def test_later_independent_success_refreshes_durable_evidence(self):
        attempts = [
            Attempt("pointers", BASE, correct=True),
            Attempt("pointers", BASE + timedelta(days=2), correct=True),
            Attempt("pointers", BASE + timedelta(days=35), correct=True),
        ]
        self.assertEqual(
            mastery_for("pointers", attempts, now=BASE + timedelta(days=40)),
            Mastery.DURABLE,
        )

    def test_old_mastery_becomes_refresh_due(self):
        attempts = [
            Attempt("pointers", BASE, correct=True),
            Attempt("pointers", BASE + timedelta(days=2), correct=True),
        ]
        self.assertEqual(
            mastery_for("pointers", attempts, now=BASE + timedelta(days=40)),
            Mastery.REFRESH_DUE,
        )


if __name__ == "__main__":
    unittest.main()
