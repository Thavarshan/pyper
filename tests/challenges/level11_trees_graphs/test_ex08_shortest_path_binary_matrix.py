"""Tests for challenges/level11_trees_graphs/ex08_shortest_path_binary_matrix.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level11_trees_graphs/test_ex08_shortest_path_binary_matrix.py -v
"""

import copy

import pytest

from challenges.level11_trees_graphs.ex08_shortest_path_binary_matrix import (
    shortest_path_binary_matrix,
)

# Tests derived from the challenge rules and edge cases.


@pytest.mark.parametrize(
    "grid, expected",
    [
        ([[0]], 1),
        ([[1]], -1),
        ([[1, 0], [0, 0]], -1),
        ([[0, 0], [0, 1]], -1),
        ([[0, 1], [1, 0]], 2),
        ([[0, 0, 0], [1, 1, 0], [1, 1, 0]], 4),
        ([[0, 0, 0], [1, 1, 1], [0, 0, 0]], -1),
        ([[0, 0, 0], [0, 0, 0], [0, 0, 0]], 3),
        ([[0, 1], [1, 1]], -1),
    ],
)
def test_finds_shortest_eight_direction_path_or_reports_unreachable(grid, expected):
    snapshot = copy.deepcopy(grid)
    assert shortest_path_binary_matrix(grid) == expected
    assert grid == snapshot


def test_finds_winding_path_with_expected_cell_count_and_leaves_grid_unchanged():
    grid = [
        [0, 1, 0, 0, 0],
        [0, 1, 0, 1, 0],
        [0, 1, 0, 1, 0],
        [0, 1, 0, 1, 0],
        [0, 0, 0, 1, 0],
    ]
    snapshot = copy.deepcopy(grid)
    assert shortest_path_binary_matrix(grid) == 13
    assert grid == snapshot


def test_empty_grid_is_rejected():
    with pytest.raises(ValueError):
        shortest_path_binary_matrix([])
