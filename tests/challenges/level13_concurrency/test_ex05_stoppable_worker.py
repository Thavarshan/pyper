"""Tests for challenges/level13_concurrency/ex05_stoppable_worker.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level13_concurrency/test_ex05_stoppable_worker.py -v
"""

import threading
import time

import pytest

from challenges.level13_concurrency.ex05_stoppable_worker import RepeatingWorker

# Tests derived from the challenge rules and edge cases.


def _wait_until(predicate, timeout=2.0):
    deadline = time.perf_counter() + timeout
    while time.perf_counter() < deadline:
        if predicate():
            return True
        time.sleep(0.01)
    return predicate()


@pytest.mark.timeout(10)
def test_initial_state_and_successful_run_reports_running_without_error():
    started = threading.Event()
    worker = RepeatingWorker(started.set, interval=60)
    assert worker.is_running is False
    assert worker.runs == 0
    assert worker.error is None
    try:
        worker.start()
        assert started.wait(timeout=2)
        assert _wait_until(lambda: worker.runs == 1)
        assert worker.is_running is True
        assert worker.error is None
    finally:
        worker.stop()
    assert worker.is_running is False
    assert worker.error is None


@pytest.mark.timeout(10)
def test_worker_runs_immediately_and_stop_wakes_long_interval():
    started = threading.Event()
    worker = RepeatingWorker(started.set, interval=60)
    try:
        worker.start()
        assert started.wait(timeout=2)
        assert _wait_until(lambda: worker.runs >= 1)
        start = time.perf_counter()
        assert worker.stop() is None
        assert time.perf_counter() - start < 0.5
        assert worker.is_running is False
    finally:
        worker.stop()


@pytest.mark.timeout(10)
def test_runs_stop_increasing_after_worker_is_stopped():
    worker = RepeatingWorker(lambda: None, interval=0.01)
    try:
        worker.start()
        assert _wait_until(lambda: worker.runs >= 3)
        worker.stop()
        runs_at_stop = worker.runs
        time.sleep(0.1)
        assert worker.runs == runs_at_stop
    finally:
        worker.stop()


@pytest.mark.timeout(10)
def test_worker_waits_between_repeated_runs():
    worker = RepeatingWorker(lambda: None, interval=0.1)
    try:
        worker.start()
        time.sleep(0.35)
        worker.stop()
        assert 2 <= worker.runs <= 6
    finally:
        worker.stop()


def test_worker_cannot_be_started_twice_or_restarted_after_stop():
    worker = RepeatingWorker(lambda: None, interval=60)
    try:
        worker.start()
        assert _wait_until(lambda: worker.runs >= 1)
        with pytest.raises(RuntimeError):
            worker.start()
        worker.stop()
        with pytest.raises(RuntimeError):
            worker.start()
    finally:
        worker.stop()


@pytest.mark.timeout(10)
def test_stopping_before_start_is_safe_and_later_start_still_works():
    started = threading.Event()
    worker = RepeatingWorker(started.set, interval=60)
    worker.stop()
    assert worker.runs == 0
    assert worker.is_running is False
    try:
        worker.start()
        assert started.wait(timeout=2)
        assert _wait_until(lambda: worker.runs == 1)
    finally:
        worker.stop()
    worker.stop()


@pytest.mark.timeout(10)
def test_task_error_is_stored_and_failed_run_is_not_counted():
    failure = ValueError("task failed")
    calls = 0

    def task():
        nonlocal calls
        calls += 1
        if calls == 3:
            raise failure

    worker = RepeatingWorker(task, interval=0.01)
    try:
        worker.start()
        assert _wait_until(lambda: not worker.is_running)
        assert worker.error is failure
        assert worker.runs == 2
    finally:
        worker.stop()


@pytest.mark.parametrize("interval", [0, -1])
def test_nonpositive_interval_is_rejected(interval):
    with pytest.raises(ValueError):
        RepeatingWorker(lambda: None, interval=interval)


def test_task_does_not_run_until_start_and_uses_daemon_thread():
    calls = []
    daemon_values = []
    started = threading.Event()

    def task():
        calls.append(True)
        daemon_values.append(threading.current_thread().daemon)
        started.set()

    worker = RepeatingWorker(task, interval=60)
    time.sleep(0.05)
    assert calls == []
    assert worker.runs == 0
    try:
        worker.start()
        assert started.wait(timeout=2)
        worker.stop()
        assert daemon_values == [True]
    finally:
        worker.stop()
