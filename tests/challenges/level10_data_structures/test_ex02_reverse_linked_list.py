"""Tests for challenges/level10_data_structures/ex02_reverse_linked_list.py

Tests for the challenge behavior and documented edge cases.

Tip: use @pytest.mark.parametrize over the function objects themselves so
the same tests check both reverse_list and reverse_list_recursive.

Run just this file:
    pytest tests/challenges/level10_data_structures/test_ex02_reverse_linked_list.py -v
"""

import pytest

from challenges.common.structures import linked_to_list, list_to_linked
from challenges.level10_data_structures.ex02_reverse_linked_list import (
    reverse_list,
    reverse_list_recursive,
)

# Tests derived from the challenge rules and edge cases.

REVERSE_FUNCTIONS = [reverse_list, reverse_list_recursive]


@pytest.mark.parametrize("reverse", REVERSE_FUNCTIONS)
@pytest.mark.parametrize(
    "values",
    [[], [7], [1, 2], [1, 2, 3, 4], [1, 1, 2], [-3, 0, -3]],
)
def test_both_reversals_return_reversed_values_and_reuse_nodes(reverse, values):
    head = list_to_linked(values)
    nodes = []
    current = head
    while current is not None:
        nodes.append(current)
        current = current.next

    new_head = reverse(head)

    assert linked_to_list(new_head) == list(reversed(values))
    assert new_head is (nodes[-1] if nodes else None)
    if nodes:
        assert nodes[0].next is None
        current = new_head
        reversed_nodes = []
        while current is not None:
            reversed_nodes.append(current)
            current = current.next
        assert {id(node) for node in reversed_nodes} == {id(node) for node in nodes}


@pytest.mark.parametrize("reverse", REVERSE_FUNCTIONS)
def test_both_reversals_handle_long_lists_within_the_recursion_limit(reverse):
    # The docstring notes the recursion limit, so keep this comfortably under
    # roughly 500 nodes for the recursive version.
    values = list(range(400))
    head = list_to_linked(values)

    new_head = reverse(head)

    assert linked_to_list(new_head) == values[::-1]
    assert new_head.val == values[-1]


@pytest.mark.parametrize("reverse", REVERSE_FUNCTIONS)
def test_old_head_becomes_the_tail_with_no_cycle(reverse):
    head = list_to_linked([5, 6, 7])
    old_head = head

    new_head = reverse(head)

    assert linked_to_list(new_head) == [7, 6, 5]
    assert old_head.next is None
    assert new_head is not old_head
