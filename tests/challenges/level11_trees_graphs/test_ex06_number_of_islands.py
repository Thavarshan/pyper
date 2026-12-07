"""Tests for challenges/level11_trees_graphs/ex06_number_of_islands.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level11_trees_graphs/test_ex06_number_of_islands.py -v
"""

import copy

import pytest

from challenges.level11_trees_graphs.ex06_number_of_islands import num_islands

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "grid, expected",
    [
        ([], 0),
        ([[]], 0),
        ([["0", "0"], ["0", "0"]], 0),
        ([["1", "1"], ["1", "1"]], 1),
        ([["1", "0"], ["0", "1"]], 2),
        ([["1", "0", "1"], ["1", "0", "1"], ["1", "1", "1"]], 1),
        ([["1", "0", "1", "0", "1"]], 3),
        ([["1"], ["1"], ["0"], ["1"]], 2),
        (
            [
                ["1", "1", "0", "0", "0"],
                ["1", "1", "0", "0", "0"],
                ["0", "0", "1", "0", "0"],
                ["0", "0", "0", "1", "1"],
            ],
            3,
        ),
        ([["1", "1", "1"], ["0", "1", "0"], ["1", "1", "1"]], 1),
    ],
)
def test_counts_four_directionally_connected_islands(grid, expected):
    snapshot = copy.deepcopy(grid)
    assert num_islands(grid) == expected
    assert grid == snapshot
