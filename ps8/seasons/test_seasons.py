from datetime import date
from seasons import calculate_minutes


def test_same_day():
    assert calculate_minutes(
        date(2025, 1, 1),
        date(2025, 1, 1)
    ) == 0


def test_one_day():
    assert calculate_minutes(
        date(2025, 1, 1),
        date(2025, 1, 2)
    ) == 1440


def test_one_year():
    assert calculate_minutes(
        date(2024, 1, 1),
        date(2025, 1, 1)
    ) == 527040


def test_leap_year():
    assert calculate_minutes(
        date(2024, 2, 28),
        date(2024, 3, 1)
    ) == 2880
