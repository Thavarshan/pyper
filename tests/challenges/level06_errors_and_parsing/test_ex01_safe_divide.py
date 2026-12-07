"""Tests for challenges/level06_errors_and_parsing/ex01_safe_divide.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level06_errors_and_parsing/test_ex01_safe_divide.py -v
"""

import pytest

from challenges.level06_errors_and_parsing.ex01_safe_divide import safe_divide, divide_all

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "a, b, expected",
    [(10, 4, 2.5), (6, 3, 2.0), (-6, 4, -1.5), (0, 5, 0.0)],
)
def test_safe_divide_uses_true_division(a, b, expected):
    result = safe_divide(a, b)
    assert result == pytest.approx(expected)
    assert isinstance(result, float)


@pytest.mark.parametrize("divisor", [0, 0.0])
def test_zero_divisors_return_the_given_default(divisor):
    assert safe_divide(1, divisor) is None
    assert safe_divide(1, divisor, "n/a") == "n/a"
    assert safe_divide(1, divisor, 0) == 0


@pytest.mark.parametrize("default", ["n/a", 0, float("inf")])
def test_accepts_any_default_value(default):
    assert safe_divide(1, 0, default) == default


def test_only_zero_division_is_caught():
    with pytest.raises(TypeError):
        safe_divide("6", 2)


def test_divide_all_handles_empty_and_multiple_zero_divisors_in_order():
    assert divide_all([]) == []
    assert divide_all([(4, 2), (1, 0), (2, 0), (9, 3)], 0) == [2.0, 0, 0, 3.0]


def test_divide_all_returns_new_list_and_does_not_modify_pairs():
    pairs = [(10, 2), (3, 0), (9, 3)]
    original = pairs.copy()
    result = divide_all(pairs, -1)
    assert result == [5.0, -1, 3.0]
    assert result is not pairs
    assert pairs == original


@pytest.mark.parametrize("default", [None, "n/a"])
def test_divide_all_passes_the_default_to_each_zero_divisor(default):
    assert divide_all([(8, 2), (1, 0), (6, 3)], default) == [4.0, default, 2.0]
