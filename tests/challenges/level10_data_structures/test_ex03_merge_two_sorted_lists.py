"""Tests for challenges/level10_data_structures/ex03_merge_two_sorted_lists.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level10_data_structures/test_ex03_merge_two_sorted_lists.py -v
"""

import pytest

from challenges.common.structures import linked_to_list, list_to_linked
from challenges.level10_data_structures.ex03_merge_two_sorted_lists import merge_two_lists

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "left, right, expected",
    [
        ([], [], []),
        ([1, 2], [], [1, 2]),
        ([], [1, 2], [1, 2]),
        ([1, 2], [5, 6], [1, 2, 5, 6]),
        ([5], [1, 2, 3, 7, 9], [1, 2, 3, 5, 7, 9]),
        ([1, 1, 3], [1, 3], [1, 1, 1, 3, 3]),
        ([-3, 0], [-5, 2], [-5, -3, 0, 2]),
        ([1, 4, 8], [2, 3, 9], [1, 2, 3, 4, 8, 9]),
        ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
        ([], [0], [0]),
    ],
)
def test_merges_sorted_linked_lists(left, right, expected):
    result = merge_two_lists(list_to_linked(left), list_to_linked(right))
    assert linked_to_list(result) == expected


def test_both_empty_inputs_return_none():
    assert merge_two_lists(None, None) is None


def test_reuses_every_input_node_without_creating_or_dropping_any():
    left = list_to_linked([1, 3, 5])
    right = list_to_linked([2, 3, 6, 8])

    input_nodes = []
    for head in (left, right):
        current = head
        while current is not None:
            input_nodes.append(current)
            current = current.next

    result = merge_two_lists(left, right)

    result_nodes = []
    current = result
    while current is not None:
        result_nodes.append(current)
        current = current.next

    assert len(result_nodes) == len(input_nodes)
    assert {id(node) for node in result_nodes} == {id(node) for node in input_nodes}
    assert linked_to_list(result) == [1, 2, 3, 3, 5, 6, 8]


@pytest.mark.parametrize(
    "left, right, expected",
    [
        ([1, 2], [], [1, 2]),
        ([], [1, 2], [1, 2]),
        ([-2, -1, 0], [-3, 4], [-3, -2, -1, 0, 4]),
        ([2, 2, 2], [2, 2], [2, 2, 2, 2, 2]),
    ],
)
def test_one_empty_list_and_equal_values_are_handled(left, right, expected):
    result = merge_two_lists(list_to_linked(left), list_to_linked(right))
    assert linked_to_list(result) == expected
