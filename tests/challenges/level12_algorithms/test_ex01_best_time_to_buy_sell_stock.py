"""Tests for challenges/level12_algorithms/ex01_best_time_to_buy_sell_stock.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level12_algorithms/test_ex01_best_time_to_buy_sell_stock.py -v
"""

import random

import pytest

from challenges.level12_algorithms.ex01_best_time_to_buy_sell_stock import max_profit

# Tests derived from the challenge rules and edge cases.


def _brute_force_max_profit(prices):
    best = 0
    for buy in range(len(prices)):
        for sell in range(buy + 1, len(prices)):
            best = max(best, prices[sell] - prices[buy])
    return best


@pytest.mark.parametrize(
    "prices, expected",
    [
        ([], 0),
        ([5], 0),
        ([7, 6, 4, 3, 1], 0),
        ([1, 2, 3, 4], 3),
        ([2, 4, 1], 2),
        ([3, 3, 3], 0),
        ([3, 8, 1, 2], 5),
        ([7, 1, 5, 3, 6, 4], 5),
    ],
)
def test_max_profit_uses_a_buy_before_sell_trade(prices, expected):
    assert max_profit(prices) == expected


def test_max_profit_matches_brute_force_on_random_lists():
    rng = random.Random(121)
    for _ in range(100):
        prices = [rng.randint(0, 10_000) for _ in range(rng.randrange(20))]
        assert max_profit(prices) == _brute_force_max_profit(prices)


def test_max_profit_does_not_modify_prices():
    prices = [7, 1, 5, 3, 6, 4]
    original = prices.copy()
    max_profit(prices)
    assert prices == original
