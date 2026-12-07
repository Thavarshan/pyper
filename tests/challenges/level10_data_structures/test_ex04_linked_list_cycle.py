"""Tests for challenges/level10_data_structures/ex04_linked_list_cycle.py

Tests for the challenge behavior and documented edge cases.

WARNING: never call linked_to_list() on a list that has a cycle - it will
loop forever. Build the list with list_to_linked(), THEN create the cycle
by re-pointing the last node's .next by hand.

Run just this file:
    pytest tests/challenges/level10_data_structures/test_ex04_linked_list_cycle.py -v
"""

import pytest

from challenges.common.structures import ListNode, list_to_linked
from challenges.level10_data_structures.ex04_linked_list_cycle import has_cycle

# Tests derived from the challenge rules and edge cases.

def test_empty_and_acyclic_lists_have_no_cycle():
    assert has_cycle(None) is False
    assert has_cycle(list_to_linked([1])) is False
    assert has_cycle(list_to_linked([1, 2, 1, 3])) is False
    assert has_cycle(list_to_linked([1, 2])) is False


def test_detects_a_single_node_cycle():
    node = ListNode(1)
    node.next = node
    assert has_cycle(node) is True


def test_detects_two_nodes_pointing_to_each_other():
    first, second = ListNode(1), ListNode(2)
    first.next = second
    second.next = first
    assert has_cycle(first) is True


def test_detects_tail_cycle_to_head_and_to_an_interior_node():
    head = list_to_linked([1, 2, 3, 4])
    tail = head
    while tail.next is not None:
        tail = tail.next
    tail.next = head
    assert has_cycle(head) is True

    head = list_to_linked([1, 2, 3, 4])
    target = head.next
    tail = target.next.next
    tail.next = target
    assert has_cycle(head) is True


def test_detects_a_cycle_that_starts_away_from_the_head():
    head = list_to_linked([1, 2, 3, 4, 5])
    third = head.next.next
    third.next = third
    assert has_cycle(head) is True


def test_cycle_of_odd_and_even_lengths():
    for values, index in (([1, 2, 3], 1), ([1, 2, 3, 4], 1), ([1, 2, 3, 4, 5], 3)):
        head = list_to_linked(values)
        nodes = []
        current = head
        while current is not None:
            nodes.append(current)
            current = current.next
        nodes[-1].next = nodes[index]
        assert has_cycle(head) is True


def test_long_list_with_repeated_values_but_no_cycle():
    assert has_cycle(list_to_linked([7] * 1000)) is False
    assert has_cycle(list_to_linked(list(range(1000)))) is False


def test_detection_does_not_modify_the_list():
    head = list_to_linked([1, 2, 3, 4])
    target = head.next
    tail = head.next.next.next
    tail.next = target

    before = {}
    current = head
    while id(current) not in before:
        before[id(current)] = (
            current.val,
            id(current.next) if current.next is not None else None,
        )
        current = current.next

    assert has_cycle(head) is True

    after = {}
    current = head
    while id(current) not in after:
        after[id(current)] = (
            current.val,
            id(current.next) if current.next is not None else None,
        )
        current = current.next

    assert after == before
