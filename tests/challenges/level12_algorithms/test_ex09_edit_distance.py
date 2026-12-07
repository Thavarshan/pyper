"""Tests for challenges/level12_algorithms/ex09_edit_distance.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level12_algorithms/test_ex09_edit_distance.py -v
"""

import pytest

from challenges.level12_algorithms.ex09_edit_distance import min_distance

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "left, right, expected",
    [
        ("", "", 0),
        ("abc", "", 3),
        ("", "abc", 3),
        ("ab", "abc", 1),
        ("abc", "ab", 1),
        ("same", "same", 0),
        ("cat", "cut", 1),
        ("a", "A", 1),
        ("horse", "ros", 3),
        ("kitten", "sitting", 3),
        ("abc", "xyz", 3),
        ("intention", "execution", 5),
    ],
)
def test_minimum_edit_distance(left, right, expected):
    assert min_distance(left, right) == expected


@pytest.mark.parametrize("left, right", [("horse", "ros"), ("kitten", "sitting"), ("", "word")])
def test_edit_distance_is_symmetric(left, right):
    assert min_distance(left, right) == min_distance(right, left)
