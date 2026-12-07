"""Tests for challenges/level08_classes/ex04_queue_with_stacks.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level08_classes/test_ex04_queue_with_stacks.py -v
"""

import pytest

from challenges.level08_classes.ex04_queue_with_stacks import MyQueue

# Tests derived from the challenge rules and edge cases.

def test_new_queue_is_empty():
    queue = MyQueue()
    assert queue.empty() is True
    assert len(queue) == 0


def test_push_returns_none():
    queue = MyQueue()
    assert queue.push(1) is None


def test_push_and_pop_follow_fifo_order():
    queue = MyQueue()
    for item in [1, 2, 3]:
        queue.push(item)
    assert [queue.pop(), queue.pop(), queue.pop()] == [1, 2, 3]
    assert queue.empty() is True


def test_interleaved_pushes_and_pops_preserve_fifo_order():
    queue = MyQueue()
    queue.push(1)
    queue.push(2)
    assert queue.pop() == 1
    queue.push(3)
    assert [queue.pop(), queue.pop()] == [2, 3]


def test_peek_does_not_remove_item():
    queue = MyQueue()
    queue.push("first")
    queue.push("second")
    assert queue.peek() == "first"
    assert len(queue) == 2
    assert queue.pop() == "first"


def test_none_is_a_valid_queued_item():
    queue = MyQueue()
    queue.push(None)
    assert len(queue) == 1
    assert queue.empty() is False
    assert queue.pop() is None


@pytest.mark.parametrize(
    "method, message",
    [("pop", "pop from empty queue"), ("peek", "peek from empty queue")],
)
def test_empty_pop_and_peek_raise_with_clear_messages(method, message):
    with pytest.raises(IndexError, match=message):
        getattr(MyQueue(), method)()


def test_large_queue_can_be_drained_in_insertion_order():
    queue = MyQueue()
    for value in range(10_000):
        queue.push(value)
    assert [queue.pop() for _ in range(10_000)] == list(range(10_000))
    assert queue.empty() is True
