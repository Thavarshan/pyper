"""Tests for challenges/level13_concurrency/ex08_asyncio_gather.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level13_concurrency/test_ex08_asyncio_gather.py -v
"""

import asyncio
import time

import pytest

from challenges.level13_concurrency.ex08_asyncio_gather import gather_in_order, with_timeout

# Tests derived from the challenge rules and edge cases.


@pytest.mark.timeout(10)
def test_gather_runs_jobs_concurrently_and_preserves_input_order():
    async def run():
        async def job(value, delay):
            await asyncio.sleep(delay)
            return value

        funcs = [
            lambda: job("slow", 0.1),
            lambda: job("fast", 0.0),
            lambda: job("middle", 0.03),
        ]
        start = time.perf_counter()
        results = await gather_in_order(funcs)
        elapsed = time.perf_counter() - start
        assert results == ["slow", "fast", "middle"]
        assert elapsed < 0.3

    asyncio.run(run())


@pytest.mark.timeout(10)
def test_gather_five_slow_jobs_overlap_and_finish_in_under_point_six():
    async def run():
        async def job(value):
            await asyncio.sleep(0.2)
            return value

        funcs = [lambda value=value: job(value) for value in range(5)]
        start = time.perf_counter()
        results = await gather_in_order(funcs)
        elapsed = time.perf_counter() - start

        assert results == list(range(5))
        assert elapsed < 0.6

    asyncio.run(run())


def test_gather_handles_empty_jobs_and_propagates_job_exception():
    async def run():
        assert await gather_in_order([]) == []

        async def fail():
            raise KeyError("missing")

        with pytest.raises(KeyError, match="missing"):
            await gather_in_order([fail])

    asyncio.run(run())


def test_with_timeout_returns_fast_result_and_default_for_slow_job():
    async def run():
        async def fast():
            await asyncio.sleep(0)
            return "done"

        async def slow():
            await asyncio.sleep(5)
            return "late"

        assert await with_timeout(fast, 1, "default") == "done"
        start = time.perf_counter()
        assert await with_timeout(slow, 0.05, "default") == "default"
        assert time.perf_counter() - start < 0.5

    asyncio.run(run())


def test_with_timeout_cancels_slow_task_and_propagates_task_errors():
    events = []

    async def run():
        async def slow():
            try:
                await asyncio.sleep(5)
            except asyncio.CancelledError:
                events.append("cancelled")
                raise

        assert await with_timeout(slow, 0.01, None) is None

        async def fail():
            raise LookupError("job failed")

        with pytest.raises(LookupError, match="job failed"):
            await with_timeout(fail, 1, None)

    asyncio.run(run())
    assert events == ["cancelled"]


@pytest.mark.timeout(10)
def test_with_timeout_allows_zero_seconds_and_returns_default_for_slow_job():
    async def run():
        async def slow():
            await asyncio.sleep(5)
            return "late"

        start = time.perf_counter()
        result = await with_timeout(slow, 0, "default")
        assert result == "default"
        assert time.perf_counter() - start < 0.5

    asyncio.run(run())


def test_with_timeout_rejects_negative_seconds():
    async def run():
        async def job():
            return 1

        with pytest.raises(ValueError):
            await with_timeout(job, -1, None)

    asyncio.run(run())
