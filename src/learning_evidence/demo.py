"""A synthetic learning history: ``python -m learning_evidence.demo``."""

from datetime import datetime, timedelta, timezone

from . import Attempt, mastery_for


def main() -> None:
    start = datetime(2026, 1, 1, tzinfo=timezone.utc)
    attempts = [
        Attempt("python-loops", start, correct=True, help_level=1),
        Attempt("python-loops", start + timedelta(days=1), correct=True),
        Attempt("python-loops", start + timedelta(days=3), correct=True),
        Attempt("python-loops", start + timedelta(days=35), correct=True),
    ]
    checkpoints = [
        ("before_practice", start - timedelta(minutes=1)),
        ("assisted", start),
        ("first_independent", start + timedelta(days=1)),
        ("spaced_independent", start + timedelta(days=3)),
        ("after_31_days", start + timedelta(days=34)),
        ("refreshed_independently", start + timedelta(days=35)),
    ]

    for label, at in checkpoints:
        state = mastery_for("python-loops", attempts, now=at)
        print(f"{label}: {state.value}")


if __name__ == "__main__":
    main()
