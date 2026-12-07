"""Tests for challenges/level13_concurrency/ex04_producer_consumer.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level13_concurrency/test_ex04_producer_consumer.py -v
"""

import threading
import time

import pytest

from challenges.level13_concurrency.ex04_producer_consumer import process_with_workers

# Tests derived from the challenge rules and edge cases.


@pytest.mark.timeout(10)
def test_results_follow_input_order_even_when_workers_finish_out_of_order():
    completed = []
    lock = threading.Lock()

    def worker(value):
        time.sleep(value * 0.02)
        with lock:
            completed.append(value)
        return value

    assert process_with_workers([3, 2, 1], worker, num_workers=3) == [3, 2, 1]
    assert completed == [1, 2, 3]


@pytest.mark.timeout(10)
def test_worker_pool_processes_in_parallel_with_at_most_configured_workers():
    active = 0
    maximum = 0
    lock = threading.Lock()

    def worker(value):
        nonlocal active, maximum
        with lock:
            active += 1
            maximum = max(maximum, active)
        try:
            time.sleep(0.03)
            return value * 2
        finally:
            with lock:
                active -= 1

    assert process_with_workers(list(range(12)), worker, num_workers=3) == [
        value * 2 for value in range(12)
    ]
    assert maximum == 3


@pytest.mark.timeout(10)
def test_default_worker_count_runs_eight_tasks_in_bounded_parallel_rounds():
    start = time.perf_counter()
    result = process_with_workers(list(range(8)), lambda value: time.sleep(0.2) or value)
    elapsed = time.perf_counter() - start
    assert result == list(range(8))
    assert 0.35 <= elapsed < 0.8


def test_documented_example_with_default_worker_count_and_builtin_worker():
    assert process_with_workers(["a", "bb", "ccc"], len) == [1, 2, 3]


def test_single_worker_is_sequential_and_extra_workers_are_allowed():
    calls = []
    assert process_with_workers([3, 2, 1], lambda value: calls.append(value) or value, 1) == [
        3,
        2,
        1,
    ]
    assert calls == [3, 2, 1]
    assert process_with_workers([1, 2, 3], lambda value: value, 10) == [1, 2, 3]


def test_each_item_runs_once_and_empty_input_returns_empty_list():
    calls = []
    items = list(range(50))
    original = items.copy()
    assert process_with_workers(items, lambda value: calls.append(value) or value, 4) == items
    assert items == original
    assert sorted(calls) == items
    assert len(calls) == len(items)
    assert process_with_workers([], lambda value: value, 4) == []


@pytest.mark.timeout(10)
def test_worker_threads_are_joined_before_return():
    existing = set(threading.enumerate())
    process_with_workers([1, 2, 3, 4], lambda value: time.sleep(0.01), 2)
    assert set(threading.enumerate()) <= existing


@pytest.mark.parametrize("num_workers", [0, -1])
def test_nonpositive_worker_count_is_rejected_even_for_empty_input(num_workers):
    with pytest.raises(ValueError):
        process_with_workers([], lambda value: value, num_workers)
