"""Tests for challenges/level10_data_structures/ex05_min_stack.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level10_data_structures/test_ex05_min_stack.py -v
"""

import pytest

from challenges.level10_data_structures.ex05_min_stack import MinStack

# Tests derived from the challenge rules and edge cases.

def test_empty_min_stack_has_length_zero_and_raises_for_read_operations():
    stack = MinStack()
    assert len(stack) == 0
    for operation in [stack.pop, stack.top, stack.get_min]:
        with pytest.raises(IndexError):
            operation()


def test_push_returns_none_and_top_does_not_remove():
    stack = MinStack()
    assert stack.push(2) is None
    assert stack.push(1) is None
    assert stack.top() == 1
    assert len(stack) == 2
    assert stack.get_min() == 1


def test_push_top_and_get_min_for_single_item():
    stack = MinStack()
    stack.push(5)
    assert len(stack) == 1
    assert stack.top() == 5
    assert stack.get_min() == 5


def test_documented_example_sequence():
    stack = MinStack()
    stack.push(-2)
    stack.push(0)
    stack.push(-3)
    assert stack.get_min() == -3
    assert stack.pop() == -3
    assert stack.top() == 0
    assert stack.get_min() == -2
    assert len(stack) == 2


def test_duplicate_minimum_remains_after_one_duplicate_is_popped():
    stack = MinStack()
    stack.push(1)
    stack.push(1)
    assert stack.pop() == 1
    assert stack.get_min() == 1


def test_duplicate_minimum_survives_until_both_copies_are_popped():
    stack = MinStack()
    stack.push(5)
    stack.push(1)
    stack.push(1)
    assert stack.pop() == 1
    assert stack.get_min() == 1
    assert stack.pop() == 1
    assert stack.get_min() == 5


def test_minimum_updates_as_values_are_popped():
    decreasing = MinStack()
    for value in [5, 3, 1]:
        decreasing.push(value)
    assert [decreasing.get_min(), decreasing.pop(), decreasing.get_min()] == [1, 1, 3]
    assert [decreasing.pop(), decreasing.get_min()] == [3, 5]

    increasing = MinStack()
    for value in [1, 3, 5]:
        increasing.push(value)
        assert increasing.get_min() == 1


def test_negative_values_and_mixed_duplicates():
    stack = MinStack()
    for value in [-1, -5, 3, -5]:
        stack.push(value)
    assert stack.get_min() == -5
    assert stack.pop() == -5
    assert stack.get_min() == -5
    assert stack.pop() == 3
    assert stack.get_min() == -5
    assert stack.pop() == -5
    assert stack.get_min() == -1


def test_stack_returns_to_empty_behavior_after_draining():
    stack = MinStack()
    stack.push(4)
    stack.pop()
    assert len(stack) == 0
    for operation in [stack.pop, stack.top, stack.get_min]:
        with pytest.raises(IndexError):
            operation()


def test_stretch_get_max_when_available():
    stack = MinStack()
    if not hasattr(stack, "get_max"):
        pytest.skip("optional stretch goal get_max is not implemented")

    for value in [5, 3, 7, 7, -1]:
        stack.push(value)
    assert stack.get_max() == 7
    stack.pop()
    assert stack.get_max() == 7
    stack.pop()
    assert stack.get_max() == 7
    stack.pop()
    assert stack.get_max() == 5
    assert stack.get_min() == 3
