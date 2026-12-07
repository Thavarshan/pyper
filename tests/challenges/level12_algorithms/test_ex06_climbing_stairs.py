"""Tests for challenges/level12_algorithms/ex06_climbing_stairs.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level12_algorithms/test_ex06_climbing_stairs.py -v
"""

import pytest

from challenges.level12_algorithms.ex06_climbing_stairs import climb_stairs

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "n, expected",
    [(0, 1), (1, 1), (2, 2), (3, 3), (4, 5), (5, 8), (10, 89)],
)
def test_known_stair_counts(n, expected):
    assert climb_stairs(n) == expected


def test_large_count_uses_arbitrary_precision_and_completes():
    result = climb_stairs(1000)
    assert isinstance(result, int)
    assert len(str(result)) == 209


def test_counts_follow_the_recurrence():
    values = [climb_stairs(n) for n in range(21)]
    assert all(values[n] == values[n - 1] + values[n - 2] for n in range(2, 21))


def test_negative_step_count_is_rejected():
    with pytest.raises(ValueError):
        climb_stairs(-1)


@pytest.mark.parametrize("n", [-1, -2, -100])
def test_all_negative_step_counts_are_rejected(n):
    with pytest.raises(ValueError):
        climb_stairs(n)
