"""Tests for challenges/level12_algorithms/ex07_coin_change.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level12_algorithms/test_ex07_coin_change.py -v
"""

import pytest

from challenges.level12_algorithms.ex07_coin_change import coin_change

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "coins, amount, expected",
    [
        ([1], 0, 0),
        ([2], 3, -1),
        ([5], 3, -1),
        ([1, 2, 5], 11, 3),
        ([1, 3, 4], 6, 2),
        ([5], 20, 4),
        ([5, 1, 2], 11, 3),
        ([1, 2, 2, 5], 11, 3),
        ([1, 5, 10, 25], 30, 2),
    ],
)
def test_finds_minimum_number_of_coins_or_reports_impossible(coins, amount, expected):
    original = coins.copy()
    assert coin_change(coins, amount) == expected
    assert coins == original


def test_large_amount_is_supported():
    assert coin_change([1, 5, 10, 25], 10_000) == 400


@pytest.mark.parametrize(
    "coins, amount",
    [([1, 2], -1), ([], 5), ([], 0), ([0, 1], 3), ([-1, 2], 3)],
)
def test_invalid_coins_or_amount_raise_value_error(coins, amount):
    with pytest.raises(ValueError):
        coin_change(coins, amount)
