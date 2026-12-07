"""Tests for challenges/level12_algorithms/ex02_container_with_most_water.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level12_algorithms/test_ex02_container_with_most_water.py -v
"""

import random

import pytest

from challenges.level12_algorithms.ex02_container_with_most_water import max_area

# Tests derived from the challenge rules and edge cases.


def _brute_force_max_area(height):
    best = 0
    for i in range(len(height)):
        for j in range(i + 1, len(height)):
            best = max(best, (j - i) * min(height[i], height[j]))
    return best


@pytest.mark.parametrize(
    "height, expected",
    [
        ([], 0),
        ([5], 0),
        ([3, 7], 3),
        ([0, 5], 0),
        ([4, 3, 2, 1, 4], 16),
        ([1, 9, 9, 1], 9),
        ([4, 4, 4, 4], 12),
        ([1, 8, 6, 2, 5, 4, 8, 3, 7], 49),
    ],
)
def test_max_area_uses_width_and_shorter_wall(height, expected):
    assert max_area(height) == expected


def test_max_area_matches_brute_force_on_random_walls():
    rng = random.Random(211)
    for _ in range(100):
        height = [rng.randint(0, 10_000) for _ in range(rng.randrange(20))]
        assert max_area(height) == _brute_force_max_area(height)


def test_max_area_does_not_modify_heights():
    height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    original = height.copy()
    max_area(height)
    assert height == original
