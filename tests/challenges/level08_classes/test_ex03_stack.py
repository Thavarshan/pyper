"""Tests for challenges/level08_classes/ex03_stack.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level08_classes/test_ex03_stack.py -v
"""

import pytest

from challenges.level08_classes.ex03_stack import Stack

# Tests derived from the challenge rules and edge cases.

def test_empty_stack_reports_empty_length_and_iteration():
    stack = Stack()
    assert stack.is_empty() is True
    assert len(stack) == 0
    assert list(stack) == []


def test_truthiness_follows_length():
    assert bool(Stack()) is False
    assert bool(Stack([1])) is True


def test_push_returns_none():
    stack = Stack()
    assert stack.push("a") is None


def test_constructor_accepts_any_iterable_with_last_item_on_top():
    assert list(Stack((1, 2, 3))) == [3, 2, 1]
    assert Stack((1, 2, 3)).peek() == 3
    assert list(Stack(x for x in range(3))) == [2, 1, 0]


@pytest.mark.parametrize(
    "method, message",
    [("pop", "pop from empty stack"), ("peek", "peek from empty stack")],
)
def test_empty_pop_and_peek_raise_with_clear_messages(method, message):
    with pytest.raises(IndexError, match=message):
        getattr(Stack(), method)()


def test_stack_is_lifo_and_pop_returns_original_object():
    stack = Stack()
    item = object()
    stack.push(1)
    stack.push(2)
    stack.push(item)
    assert stack.pop() is item
    assert [stack.pop(), stack.pop()] == [2, 1]
    assert stack.is_empty() is True


def test_peek_does_not_remove_top_and_none_is_a_valid_item():
    stack = Stack()
    stack.push(None)
    assert stack.is_empty() is False
    assert stack.peek() is None
    assert len(stack) == 1
    assert stack.pop() is None


def test_iteration_lists_top_to_bottom_without_mutating_stack():
    stack = Stack([1, 2, 3])
    assert list(stack) == [3, 2, 1]
    assert len(stack) == 3
    assert stack.peek() == 3


def test_initial_items_are_copied_and_stacks_are_independent():
    items = [1, 2, 3]
    first = Stack(items)
    first.push(4)
    assert items == [1, 2, 3]
    second = Stack()
    second.push("x")
    assert list(second) == ["x"]
    assert list(first) == [4, 3, 2, 1]


def test_stack_repr():
    assert repr(Stack()) == "Stack([])"
    assert repr(Stack([1, 2, 3])) == "Stack([1, 2, 3])"
