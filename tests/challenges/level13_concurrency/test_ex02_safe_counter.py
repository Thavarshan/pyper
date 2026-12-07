"""Tests for challenges/level13_concurrency/ex02_safe_counter.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level13_concurrency/test_ex02_safe_counter.py -v
"""

import sys
import threading

import pytest

from challenges.level13_concurrency.ex02_safe_counter import SafeCounter, increment_many

# Tests derived from the challenge rules and edge cases.


def test_counter_starts_at_given_value_and_supports_zero_and_negative_deltas():
    counter = SafeCounter()
    assert counter.value == 0
    assert SafeCounter(10).value == 10
    counter.increment(0)
    counter.decrement(0)
    assert counter.value == 0
    counter.decrement(5)
    assert counter.value == -5


def test_documented_example_sequence_and_mutators_return_none():
    counter = SafeCounter()
    assert counter.value == 0
    assert counter.increment() is None
    assert counter.increment(5) is None
    assert counter.value == 6
    assert counter.decrement(2) is None
    assert counter.value == 4
    assert counter.decrement(10) is None
    assert counter.value == -6
    with pytest.raises(ValueError):
        counter.increment(-1)
    assert counter.value == -6


def test_increment_many_starts_from_existing_value_and_rejects_negative():
    counter = SafeCounter(10)
    assert increment_many(counter, 3, 10) is None
    assert counter.value == 40
    with pytest.raises(ValueError):
        increment_many(counter, -1, 5)
    assert counter.value == 40


def test_negative_amounts_raise_and_preserve_value():
    counter = SafeCounter(3)
    for operation in [counter.increment, counter.decrement]:
        with pytest.raises(ValueError):
            operation(-1)
        assert counter.value == 3


def test_value_property_is_read_only():
    counter = SafeCounter(3)
    with pytest.raises(AttributeError):
        counter.value = 5


def test_increment_many_is_thread_safe_and_handles_zero_work():
    counter = SafeCounter()
    old_interval = sys.getswitchinterval()
    try:
        sys.setswitchinterval(1e-6)
        increment_many(counter, 8, 10_000)
    finally:
        sys.setswitchinterval(old_interval)
    assert counter.value == 80_000

    increment_many(counter, 0, 10)
    increment_many(counter, 4, 0)
    assert counter.value == 80_000


@pytest.mark.parametrize(
    "num_threads, increments_per_thread",
    [(-1, 1), (1, -1), (-1, -1)],
)
def test_negative_work_counts_are_rejected(num_threads, increments_per_thread):
    with pytest.raises(ValueError):
        increment_many(SafeCounter(), num_threads, increments_per_thread)


@pytest.mark.timeout(10)
def test_concurrent_increment_and_decrement_preserve_combined_total():
    counter = SafeCounter()
    barrier = threading.Barrier(8, timeout=5)
    errors = []

    def change(method, amount):
        try:
            barrier.wait()
            for _ in range(10_000):
                method(amount)
        except BaseException as exc:
            errors.append(exc)

    threads = [
        threading.Thread(target=change, args=(counter.increment, 3), daemon=True)
        for _ in range(4)
    ] + [
        threading.Thread(target=change, args=(counter.decrement, 2), daemon=True)
        for _ in range(4)
    ]
    old_interval = sys.getswitchinterval()
    try:
        sys.setswitchinterval(1e-6)
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join(timeout=5)
        assert all(not thread.is_alive() for thread in threads)
    finally:
        sys.setswitchinterval(old_interval)
    assert errors == []
    assert counter.value == 40_000
