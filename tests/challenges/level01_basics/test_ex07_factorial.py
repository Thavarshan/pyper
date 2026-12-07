"""Tests for challenges/level01_basics/ex07_factorial.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level01_basics/test_ex07_factorial.py -v
"""

import math

import pytest

from challenges.level01_basics.ex07_factorial import factorial

# Tests derived from the challenge rules and edge cases.


@pytest.mark.parametrize(
    "n, expected",
    [(0, 1), (1, 1), (5, 120), (20, 2432902008176640000)],
)
def test_factorial_known_values(n, expected):
    assert factorial(n) == expected


def test_factorial_matches_standard_library_for_small_nonnegative_integers():
    assert [factorial(n) for n in range(30)] == [math.factorial(n) for n in range(30)]


@pytest.mark.parametrize("n", [-1, -3, -100])
def test_negative_input_is_rejected(n):
    with pytest.raises(ValueError):
        factorial(n)


def test_large_values_are_supported_and_result_is_an_int():
    assert factorial(100) == math.factorial(100)
    assert isinstance(factorial(10), int)


@pytest.mark.parametrize("value", [5.0, "5", None, True, False])
def test_non_integer_inputs_are_rejected(value):
    with pytest.raises(TypeError):
        factorial(value)


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------
# Imports live inside the tests so the core tests above still run before
# you've added this function.


@pytest.mark.parametrize(
    "n, expected",
    [(0, 0), (1, 0), (4, 0), (5, 1), (9, 1), (10, 2), (25, 6), (100, 24), (1000, 249)],
)
def test_count_trailing_zeros(n, expected):
    from challenges.level01_basics.ex07_factorial import count_trailing_zeros

    assert count_trailing_zeros(n) == expected
