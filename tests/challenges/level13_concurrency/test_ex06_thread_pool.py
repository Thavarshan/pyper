"""Tests for challenges/level13_concurrency/ex06_thread_pool.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level13_concurrency/test_ex06_thread_pool.py -v
"""

import threading
import time

import pytest

from challenges.level13_concurrency.ex06_thread_pool import fastest, parallel_map

# Tests derived from the challenge rules and edge cases.


@pytest.mark.timeout(10)
def test_parallel_map_preserves_input_order_when_completion_order_differs():
    completed = []
    lock = threading.Lock()

    def transform(value):
        time.sleep(value * 0.02)
        with lock:
            completed.append(value)
        return value * 10

    assert parallel_map(transform, [3, 2, 1], max_workers=3) == [30, 20, 10]
    assert completed == [1, 2, 3]


@pytest.mark.timeout(10)
def test_parallel_map_runs_concurrently_and_respects_worker_limit():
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
            return value
        finally:
            with lock:
                active -= 1

    assert parallel_map(worker, list(range(12)), max_workers=3) == list(range(12))
    assert maximum == 3


@pytest.mark.timeout(10)
def test_parallel_map_uses_default_of_four_workers():
    start = time.perf_counter()
    result = parallel_map(lambda value: time.sleep(0.2) or value, list(range(8)))
    elapsed = time.perf_counter() - start
    assert result == list(range(8))
    assert 0.35 <= elapsed < 0.8


def test_parallel_map_empty_input_and_worker_exceptions():
    assert parallel_map(abs, []) == []
    with pytest.raises(ZeroDivisionError):
        parallel_map(lambda value: 1 / value, [1, 0, 2])


@pytest.mark.timeout(10)
def test_parallel_map_does_not_modify_items_and_runs_all_five_concurrently():
    items = [1, 2, 3, 4, 5]
    original = items.copy()

    start = time.perf_counter()
    result = parallel_map(lambda value: time.sleep(0.2) or value, items, max_workers=5)
    elapsed = time.perf_counter() - start

    assert result == items
    assert items == original
    assert elapsed < 0.6


@pytest.mark.parametrize("max_workers", [0, -3])
def test_parallel_map_rejects_nonpositive_worker_count_even_when_empty(max_workers):
    with pytest.raises(ValueError):
        parallel_map(abs, [], max_workers=max_workers)


@pytest.mark.timeout(10)
def test_fastest_returns_first_success_without_waiting_for_slow_loser():
    release = threading.Event()

    def slow():
        release.wait(timeout=5)
        return "slow"

    def fast():
        return "fast"

    try:
        start = time.perf_counter()
        result = fastest([slow, fast])
        elapsed = time.perf_counter() - start
    finally:
        release.set()

    assert result == "fast"
    assert elapsed < 0.5


@pytest.mark.timeout(10)
def test_fastest_runs_functions_concurrently_and_ignores_slow_failures():
    def slow_failure_one():
        time.sleep(0.2)
        raise ValueError("first")

    def slow_failure_two():
        time.sleep(0.2)
        raise ValueError("second")

    def successful():
        time.sleep(0.3)
        return "ok"

    start = time.perf_counter()
    result = fastest([slow_failure_one, slow_failure_two, successful])
    elapsed = time.perf_counter() - start

    assert result == "ok"
    assert elapsed < 0.5


def test_fastest_skips_failures_and_accepts_none_as_a_successful_result():
    def broken():
        raise ValueError("broken")

    assert fastest([broken, lambda: "ok"]) == "ok"
    assert fastest([lambda: None]) is None
    assert fastest([lambda: 42]) == 42


def test_fastest_rejects_empty_input_and_reports_when_every_function_fails():
    with pytest.raises(ValueError):
        fastest([])
    with pytest.raises(RuntimeError, match="all functions failed"):
        fastest([lambda: 1 / 0, lambda: 1 / 0])


@pytest.mark.timeout(10)
def test_fastest_starts_all_functions_concurrently_and_skips_all_failures():
    barrier = threading.Barrier(3, timeout=3)

    def broken():
        barrier.wait()
        raise ValueError("broken")

    def successful():
        barrier.wait()
        time.sleep(0.02)
        return "ok"

    assert fastest([broken, broken, successful]) == "ok"
