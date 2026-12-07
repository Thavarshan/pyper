"""Tests for challenges/level11_trees_graphs/ex02_invert_tree.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level11_trees_graphs/test_ex02_invert_tree.py -v
"""

import pytest

from challenges.common.structures import build_tree, tree_to_list
from challenges.level11_trees_graphs.ex02_invert_tree import invert_tree

# Tests derived from the challenge rules and edge cases.

def test_inverting_empty_and_single_node_trees():
    assert invert_tree(None) is None
    root = build_tree([1])
    assert invert_tree(root) is root
    assert tree_to_list(root) == [1]


def test_invert_tree_swaps_children_in_place():
    root = build_tree([1, 2])
    original_root = root
    assert invert_tree(root) is original_root
    assert tree_to_list(root) == [1, None, 2]


def test_invert_tree_mirrors_all_levels_and_inverting_twice_restores_tree():
    root = build_tree([4, 2, 7, 1, 3, 6, 9])
    original = [4, 2, 7, 1, 3, 6, 9]
    assert tree_to_list(invert_tree(root)) == [4, 7, 2, 9, 6, 3, 1]
    assert tree_to_list(invert_tree(root)) == original


def test_invert_tree_mirrors_small_tree():
    root = build_tree([2, 1, 3])
    assert tree_to_list(invert_tree(root)) == [2, 3, 1]


def _node_ids(root):
    ids = set()
    stack = [root] if root is not None else []
    while stack:
        node = stack.pop()
        ids.add(id(node))
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    return ids


def test_invert_tree_reuses_existing_nodes_instead_of_creating_new_ones():
    root = build_tree([4, 2, 7, 1, 3, 6, 9])
    before = _node_ids(root)
    invert_tree(root)
    assert _node_ids(root) == before
