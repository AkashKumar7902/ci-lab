"""Countdown to the GSoC 2027 proposal deadline."""

from datetime import datetime, timezone

# 30 March 2027, 18:00 UTC
DEADLINE = datetime(2027, 3, 30, 18, 0, tzinfo=timezone.utc)


def days_left(now):
    """Whole days from `now` to the deadline. Never negative."""
    return max((DEADLINE - now).days, 0)


def message(now):
    if now > DEADLINE:
        return "Proposals are closed."
    if days_left(now) == 0:
        return "Last day. Submit now."
    return f"{days_left(now)} days left to submit."
