"""Tests for challenges/level01_basics/ex05_leap_year.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level01_basics/test_ex05_leap_year.py -v
"""

import calendar

import pytest

from challenges.level01_basics.ex05_leap_year import is_leap_year

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize("year", [4, 1996, 2000, 2024])
def test_leap_years(year):
    assert is_leap_year(year) is True


@pytest.mark.parametrize("year", [1900, 2100, 2019, 2023, 1])
def test_non_leap_years(year):
    assert is_leap_year(year) is False


def test_divisibility_by_four_hundred_overrides_century_rule():
    assert is_leap_year(1600) is True
    assert is_leap_year(2000) is True


@pytest.mark.parametrize("year", [0, -1, -4])
def test_zero_and_negative_years_are_rejected(year):
    with pytest.raises(ValueError):
        is_leap_year(year)


def test_matches_gregorian_calendar_for_a_wide_range():
    assert all(is_leap_year(year) is calendar.isleap(year) for year in range(1, 3001))


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------
# Imports live inside the tests so the core tests above still run before
# you've added these functions.


def test_days_in_year():
    from challenges.level01_basics.ex05_leap_year import days_in_year

    assert days_in_year(2024) == 366
    assert days_in_year(2000) == 366
    assert days_in_year(2023) == 365
    assert days_in_year(1900) == 365


@pytest.mark.parametrize(
    "year, month, expected",
    [
        (2024, 1, 31),
        (2024, 2, 29),
        (2023, 2, 28),
        (2024, 4, 30),
        (2024, 12, 31),
    ],
)
def test_days_in_month(year, month, expected):
    from challenges.level01_basics.ex05_leap_year import days_in_month

    assert days_in_month(year, month) == expected


@pytest.mark.parametrize("month", [0, 13, -1])
def test_days_in_month_rejects_months_outside_one_to_twelve(month):
    from challenges.level01_basics.ex05_leap_year import days_in_month

    with pytest.raises(ValueError):
        days_in_month(2024, month)


@pytest.mark.parametrize(
    "start, end, expected",
    [
        (2000, 2004, [2000, 2004]),
        (1999, 2005, [2000, 2004]),
        (2023, 2025, [2024]),
        (2023, 2023, []),
    ],
)
def test_leap_years_between_includes_both_ends(start, end, expected):
    from challenges.level01_basics.ex05_leap_year import leap_years_between

    assert leap_years_between(start, end) == expected
