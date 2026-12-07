"""Tests for challenges/level13_concurrency/ex01_run_in_threads.py

Run just this file:
    pytest tests/challenges/level13_concurrency/test_ex01_run_in_threads.py -v
"""

import threading
import time

import pytest

from challenges.level13_concurrency.ex01_run_in_threads import run_in_threads


def test_example():
    assert run_in_threads(lambda x: x * 2, [1, 2, 3]) == [2, 4, 6]
    assert run_in_threads(str.upper, ["a", "b"]) == ["A", "B"]


def test_returns_a_new_list_without_modifying_inputs():
    inputs = [1, 2, 3]
    original_inputs = inputs.copy()

    results = run_in_threads(lambda x: x + 1, inputs)

    assert results == [2, 3, 4]
    assert results is not inputs
    assert inputs == original_inputs


def test_empty_inputs_return_empty_list_without_creating_threads(monkeypatch):
    def unexpected_thread(*args, **kwargs):
        raise AssertionError("empty inputs should not create any threads")

    monkeypatch.setattr(threading, "Thread", unexpected_thread)

    assert run_in_threads(lambda x: x, []) == []


def test_single_input():
    assert run_in_threads(str, [7]) == ["7"]


def test_func_is_called_once_per_item_in_its_own_thread_and_threads_are_joined():
    inputs = ["a", "b", "c"]
    barrier = threading.Barrier(len(inputs))
    lock = threading.Lock()
    calls = []
    worker_threads = []

    def identify(item):
        with lock:
            calls.append(item)
            worker_threads.append(threading.current_thread())

        # All calls must be active together; a start-then-join loop times out.
        barrier.wait(timeout=5)
        return item.upper()

    results = run_in_threads(identify, inputs)

    assert results == ["A", "B", "C"]
    assert sorted(calls) == sorted(inputs)
    assert len(calls) == len(inputs)
    assert len(worker_threads) == len(inputs)
    assert len({thread.ident for thread in worker_threads}) == len(inputs)
    assert len({thread.name for thread in worker_threads}) == len(inputs)
    assert all(thread is not threading.main_thread() for thread in worker_threads)
    assert all(not thread.is_alive() for thread in worker_threads)


def test_calls_run_at_the_same_time():
    def slow_double(x):
        time.sleep(0.2)
        return x * 2

    start = time.perf_counter()
    result = run_in_threads(slow_double, [1, 2, 3, 4, 5])
    elapsed = time.perf_counter() - start

    assert result == [2, 4, 6, 8, 10]
    assert elapsed < 0.6  # one at a time would take about 1.0 second


@pytest.mark.timeout(10)
def test_results_keep_input_order_when_calls_finish_out_of_order():
    inputs = [0, 1, 2, 3]
    ready = [threading.Event() for _ in inputs]
    lock = threading.Lock()
    completion_order = []

    def complete_in_reverse(index):
        if index < len(inputs) - 1:
            assert ready[index + 1].wait(timeout=5)

        with lock:
            completion_order.append(index)
        ready[index].set()
        return index * 10

    results = run_in_threads(complete_in_reverse, inputs)

    assert completion_order == [3, 2, 1, 0]
    assert results == [0, 10, 20, 30]


def test_none_is_a_valid_result():
    assert run_in_threads(lambda _: None, [1, 2]) == [None, None]


@pytest.mark.timeout(10)
def test_no_threads_are_left_running_after_success_or_error():
    before = threading.active_count()
    assert run_in_threads(lambda x: x + 1, [1, 2, 3]) == [2, 3, 4]
    assert threading.active_count() == before

    def fail(_):
        raise ValueError("boom")

    before = threading.active_count()
    with pytest.raises(ValueError, match="boom"):
        run_in_threads(fail, [1, 2])
    assert threading.active_count() == before


def test_earliest_input_error_wins_even_if_a_later_error_happens_first():
    later_error_happened = threading.Event()

    def fail(item):
        if item == "later":
            try:
                raise KeyError("later input failed first")
            except KeyError:
                later_error_happened.set()
                raise

        assert later_error_happened.wait(timeout=5)
        raise ValueError("earliest input error")

    with pytest.raises(ValueError, match="earliest input error"):
        run_in_threads(fail, ["earliest", "later"])


@pytest.mark.timeout(10)
def test_all_threads_finish_before_an_error_is_raised():
    release_slow = threading.Event()
    slow_started = threading.Event()
    slow_finished = threading.Event()
    worker_threads = []
    lock = threading.Lock()
    release_timer = threading.Timer(0.1, release_slow.set)

    def work(item):
        with lock:
            worker_threads.append(threading.current_thread())

        if item == "boom":
            raise ValueError("worker failed")

        slow_started.set()
        assert release_slow.wait(timeout=5)
        slow_finished.set()
        return item

    release_timer.start()
    try:
        with pytest.raises(ValueError, match="worker failed"):
            run_in_threads(work, ["boom", "slow"])

        assert slow_started.is_set()
        assert slow_finished.is_set()
        assert all(not thread.is_alive() for thread in worker_threads)
    finally:
        # Release and reap workers even if a broken implementation returns early.
        release_slow.set()
        release_timer.cancel()
        release_timer.join()
        for thread in worker_threads:
            thread.join(timeout=1)


def test_earliest_error_is_raised_for_multiple_failures():
    def check(x):
        if x < 0:
            raise ValueError(f"negative: {x}")
        return x

    with pytest.raises(ValueError, match="negative: -1"):
        run_in_threads(check, [5, -1, -2])
