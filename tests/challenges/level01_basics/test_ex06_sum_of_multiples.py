"""Tests for challenges/level01_basics/ex06_sum_of_multiples.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level01_basics/test_ex06_sum_of_multiples.py -v
"""

import pytest

from challenges.level01_basics.ex06_sum_of_multiples import sum_of_multiples

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "limit, divisors, expected",
    [
        (10, (3, 5), 23),
        (16, (3, 5), 60),
        (6, (3, 5), 8),
        (20, (7,), 21),
        (10, (), 0),
        (5, (1,), 10),
        (1000, (3, 5), 233168),
    ],
)
def test_sums_positive_multiples_below_limit(limit, divisors, expected):
    assert sum_of_multiples(limit, divisors) == expected


def test_default_divisors_are_three_and_five():
    assert sum_of_multiples(10) == 23


@pytest.mark.parametrize("limit", [-5, 0, 1])
def test_nonpositive_or_too_small_limits_have_no_positive_multiples(limit):
    assert sum_of_multiples(limit) == 0


@pytest.mark.parametrize("divisors", [(0,), (-3,), (3, 0), (5, -1)])
def test_nonpositive_divisors_are_rejected(divisors):
    with pytest.raises(ValueError):
        sum_of_multiples(10, divisors)


def test_invalid_divisor_is_rejected_even_when_limit_is_nonpositive():
    with pytest.raises(ValueError):
        sum_of_multiples(0, (0,))


def test_returns_an_int():
    assert isinstance(sum_of_multiples(10), int)
    assert isinstance(sum_of_multiples(1), int)


def test_default_divisors_match_an_explicit_three_and_five():
    assert sum_of_multiples(10) == sum_of_multiples(10, (3, 5))


def test_divisors_accept_any_iterable():
    assert sum_of_multiples(10, [3, 5]) == 23


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------


def test_huge_limits_use_inclusion_exclusion_instead_of_looping():
    assert sum_of_multiples(10**12) == 233333333333166666666668
    assert sum_of_multiples(10**12, (7,)) == 71428571428928571428571
