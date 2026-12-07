"""Tests for challenges/level11_trees_graphs/ex01_max_depth.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level11_trees_graphs/test_ex01_max_depth.py -v
"""

import pytest

from challenges.common.structures import build_tree, tree_to_list
from challenges.level11_trees_graphs.ex01_max_depth import max_depth

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "values, expected",
    [
        (None, 0),
        ([1], 1),
        ([1, 2, None, 3, None, 4], 4),
        ([1, None, 2, None, 3], 3),
        ([1, 2, 3, 4, 5, 6, 7], 3),
        ([1, 2, 3, None, None, None, 4, None, 5], 4),
        ([3, 9, 20, None, None, 15, 7], 3),
        ([1, None, 2], 2),
    ],
)
def test_max_depth_handles_empty_balanced_and_unbalanced_trees(values, expected):
    root = None if values is None else build_tree(values)
    assert max_depth(root) == expected


def test_max_depth_does_not_mutate_the_tree():
    root = build_tree([3, 9, 20, None, None, 15, 7])
    snapshot = tree_to_list(root)
    assert max_depth(root) == 3
    assert tree_to_list(root) == snapshot
