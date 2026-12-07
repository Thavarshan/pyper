"""Tests for challenges/level07_recursion/ex01_sum_digits.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level07_recursion/test_ex01_sum_digits.py -v
"""

import pytest

from challenges.level07_recursion.ex01_sum_digits import sum_digits, digital_root

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "number, expected",
    [
        (0, 0),
        (7, 7),
        (1234, 10),
        (-1234, 10),
        (-907, 16),
        (1005, 6),
        (10**100, 1),
        (int("9" * 300), 2700),
    ],
)
def test_sum_digits_handles_zero_sign_internal_zeroes_and_large_values(number, expected):
    assert sum_digits(number) == expected


@pytest.mark.parametrize(
    "number, expected",
    [
        (0, 0),
        (7, 7),
        (9, 9),
        (10, 1),
        (9875, 2),
        (-38, 2),
        (99999, 9),
        (int("9" * 300), 9),
    ],
)
def test_digital_root_reduces_to_one_digit(number, expected):
    assert digital_root(number) == expected


@pytest.mark.parametrize("value", ["12", 1.5])
def test_sum_digits_rejects_noninteger_values(value):
    with pytest.raises(TypeError):
        sum_digits(value)


@pytest.mark.parametrize("value", ["12", 1.5])
def test_digital_root_rejects_noninteger_values(value):
    with pytest.raises(TypeError):
        digital_root(value)


def test_digital_root_matches_the_constant_time_formula():
    # Stretch goal: 1 + (n - 1) % 9 agrees with the recursive version.
    for n in range(1, 10_000):
        assert digital_root(n) == 1 + (n - 1) % 9
