"""Tests for challenges/level11_trees_graphs/ex04_validate_bst.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level11_trees_graphs/test_ex04_validate_bst.py -v
"""

import pytest

from challenges.common.structures import build_tree, tree_to_list
from challenges.level11_trees_graphs.ex04_validate_bst import is_valid_bst

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "values, expected",
    [
        (None, True),
        ([1], True),
        ([2, 1, 3], True),
        ([2, 2], False),
        ([2, None, 2], False),
        ([2, 2, 2], False),
        ([5, 1, 4, None, None, 3, 6], False),
        ([5, 3, 8, 1, 6], False),
        ([8, 4, 12, 2, 6, 10, 14], True),
        ([-(2**40), None, 2**40], True),
        ([5, 1, 7, None, None, 6, 8], True),
    ],
)
def test_validates_global_bst_order_and_rejects_duplicates(values, expected):
    root = None if values is None else build_tree(values)
    assert is_valid_bst(root) is expected


def test_validate_bst_does_not_mutate_the_tree():
    root = build_tree([8, 4, 12, 2, 6, 10, 14])
    snapshot = tree_to_list(root)
    assert is_valid_bst(root) is True
    assert tree_to_list(root) == snapshot
