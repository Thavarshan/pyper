"""Tests for challenges/level11_trees_graphs/ex03_level_order.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level11_trees_graphs/test_ex03_level_order.py -v
"""

import pytest

from challenges.common.structures import build_tree, tree_to_list
from challenges.level11_trees_graphs.ex03_level_order import level_order

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "values, expected",
    [
        (None, []),
        ([7], [[7]]),
        ([1, 2, None, 3], [[1], [2], [3]]),
        ([1, 2, 3, None, 4, None, 5], [[1], [2, 3], [4, 5]]),
        ([-1, 5, 5, -3], [[-1], [5, 5], [-3]]),
        ([3, 9, 20, None, None, 15, 7], [[3], [9, 20], [15, 7]]),
    ],
)
def test_level_order_groups_values_from_left_to_right(values, expected):
    root = None if values is None else build_tree(values)
    assert level_order(root) == expected


@pytest.mark.parametrize(
    "values, depth",
    [
        ([3, 9, 20, None, None, 15, 7], 3),
        ([1], 1),
        ([1, 2, None, 3], 3),
    ],
)
def test_number_of_levels_equals_tree_depth(values, depth):
    assert len(level_order(build_tree(values))) == depth


def test_level_order_does_not_mutate_the_tree():
    root = build_tree([3, 9, 20, None, None, 15, 7])
    snapshot = tree_to_list(root)
    assert level_order(root) == [[3], [9, 20], [15, 7]]
    assert tree_to_list(root) == snapshot
