"""Tests for challenges/level13_concurrency/ex09_async_limited.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level13_concurrency/test_ex09_async_limited.py -v
"""

import asyncio
import time

import pytest

from challenges.level13_concurrency.ex09_async_limited import async_worker_pool, run_limited

# Tests derived from the challenge rules and edge cases.


def _tracked_async_jobs(values, delays=None):
    running = 0
    maximum = 0
    delays = delays or [0.02] * len(values)

    def make_job(value, delay):
        async def job():
            nonlocal running, maximum
            running += 1
            maximum = max(maximum, running)
            try:
                await asyncio.sleep(delay)
                return value
            finally:
                running -= 1

        return job

    return [make_job(value, delay) for value, delay in zip(values, delays)], lambda: maximum


@pytest.mark.timeout(10)
def test_run_limited_bounds_concurrency_and_keeps_input_order():
    async def run():
        jobs, max_running = _tracked_async_jobs(
            list(range(10)), [0.05, 0.04, 0.03, 0.02, 0.01] * 2
        )
        results = await run_limited(jobs, 3)
        assert results == list(range(10))
        assert max_running() == 3

    asyncio.run(run())


@pytest.mark.timeout(10)
def test_run_limited_runs_in_bounded_rounds_and_uses_all_permits():
    async def run():
        jobs, max_running = _tracked_async_jobs(list(range(6)), [0.1] * 6)
        start = time.perf_counter()
        await run_limited(jobs, 3)
        elapsed = time.perf_counter() - start
        assert max_running() == 3
        assert elapsed < 0.35

    asyncio.run(run())


@pytest.mark.timeout(10)
def test_run_limited_allows_a_limit_larger_than_the_number_of_jobs():
    async def run():
        jobs, max_running = _tracked_async_jobs(list(range(3)), [0.05] * 3)
        results = await run_limited(jobs, 10)
        assert results == [0, 1, 2]
        assert max_running() == 3

    asyncio.run(run())


def test_run_limited_handles_empty_input_and_propagates_exceptions():
    async def run():
        assert await run_limited([], 3) == []

        async def fail():
            raise ValueError("failed")

        with pytest.raises(ValueError, match="failed"):
            await run_limited([fail], 1)

    asyncio.run(run())


@pytest.mark.parametrize("limit", [0, -1])
def test_run_limited_rejects_nonpositive_limit(limit):
    async def run():
        with pytest.raises(ValueError):
            await run_limited([], limit)

    asyncio.run(run())


@pytest.mark.timeout(10)
def test_async_worker_pool_limits_workers_and_returns_results_in_item_order():
    async def run():
        running = 0
        maximum = 0

        async def worker(value):
            nonlocal running, maximum
            running += 1
            maximum = max(maximum, running)
            try:
                await asyncio.sleep((4 - value) * 0.02)
                return value * 2
            finally:
                running -= 1

        assert await async_worker_pool(list(range(5)), worker, num_workers=2) == [
            0,
            2,
            4,
            6,
            8,
        ]
        assert maximum == 2

    asyncio.run(run())


@pytest.mark.timeout(10)
def test_async_worker_pool_processes_falsy_items_and_accepts_more_workers_than_items():
    async def run():
        items = [None, 0, "", False]
        seen = []

        async def worker(item):
            await asyncio.sleep(0)
            seen.append(item)
            return item

        result = await async_worker_pool(items, worker, num_workers=10)
        assert result == items
        assert len(seen) == len(items)
        assert {repr(item) for item in seen} == {repr(item) for item in items}
        assert await async_worker_pool([], worker, num_workers=2) == []

    asyncio.run(run())


@pytest.mark.parametrize("num_workers", [0, -1])
def test_async_worker_pool_rejects_nonpositive_worker_count_even_for_empty_input(
    num_workers,
):
    async def run():
        async def worker(value):
            return value

        with pytest.raises(ValueError):
            await async_worker_pool([], worker, num_workers=num_workers)

    asyncio.run(run())
