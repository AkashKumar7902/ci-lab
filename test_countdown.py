from datetime import datetime, timezone

from countdown import days_left, message


def utc(*parts):
    return datetime(*parts, tzinfo=timezone.utc)


def test_hundred_days_out():
    assert days_left(utc(2026, 12, 20, 18, 0)) == 100


def test_last_day():
    assert message(utc(2027, 3, 30, 9, 0)) == "Last day. Submit now."


def test_closed():
    assert message(utc(2027, 3, 31)) == "Proposals are closed."
