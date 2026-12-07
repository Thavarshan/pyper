"""Tests for challenges/level07_recursion/ex02_power.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level07_recursion/test_ex02_power.py -v
"""

import pytest

from challenges.level07_recursion.ex02_power import power

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "base, exponent, expected",
    [
        (2, 10, 1024),
        (5, 0, 1),
        (0, 0, 1),
        (7, 1, 7),
        (0, 5, 0),
        (-3, 3, -27),
        (-2, 3, -8),
        (-2, 4, 16),
        (2, -3, 0.125),
        (0.5, 3, 0.125),
    ],
)
def test_power_handles_zero_positive_negative_and_fractional_exponents(base, exponent, expected):
    assert power(base, exponent) == pytest.approx(expected)


@pytest.mark.parametrize("base", [2, -2, 3, 0.5, -1.5])
@pytest.mark.parametrize("exponent", [-4, -3, -1, 0, 1, 2, 3, 5])
def test_power_matches_builtin_exponentiation_for_a_grid(base, exponent):
    # Stretch goal: compare against `**` over a grid of bases/exponents.
    assert power(base, exponent) == pytest.approx(base**exponent)


def test_zero_to_negative_power_raises_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        power(0, -1)


def test_large_exponent_uses_correct_result_without_linear_recursion_depth():
    base, exponent = 1.0000001, 10**7
    assert power(base, exponent) == pytest.approx(base**exponent)


def test_noninteger_exponent_is_rejected():
    with pytest.raises(TypeError):
        power(2, 2.5)
