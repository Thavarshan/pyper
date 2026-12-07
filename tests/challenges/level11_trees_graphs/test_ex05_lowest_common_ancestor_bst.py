"""Tests for challenges/level11_trees_graphs/ex05_lowest_common_ancestor_bst.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level11_trees_graphs/test_ex05_lowest_common_ancestor_bst.py -v
"""

import pytest

from challenges.common.structures import build_tree, tree_to_list
from challenges.level11_trees_graphs.ex05_lowest_common_ancestor_bst import (
    lowest_common_ancestor,
)

# Tests derived from the challenge rules and edge cases.

def test_lowest_common_ancestor_handles_split_ancestor_and_equal_nodes():
    root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    assert lowest_common_ancestor(root, 2, 8) == 6
    assert lowest_common_ancestor(root, 2, 4) == 2
    assert lowest_common_ancestor(root, 5, 5) == 5
    assert lowest_common_ancestor(root, 3, 5) == 4


def test_lca_is_independent_of_argument_order_and_handles_root_and_subtrees():
    root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    assert lowest_common_ancestor(root, 8, 2) == 6
    assert lowest_common_ancestor(root, 5, 3) == 4
    assert lowest_common_ancestor(root, 6, 3) == 6
    assert lowest_common_ancestor(root, 0, 3) == 2
    assert lowest_common_ancestor(root, 7, 9) == 8


def test_lca_does_not_mutate_the_tree():
    root = build_tree([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5])
    snapshot = tree_to_list(root)
    assert lowest_common_ancestor(root, 3, 5) == 4
    assert tree_to_list(root) == snapshot
