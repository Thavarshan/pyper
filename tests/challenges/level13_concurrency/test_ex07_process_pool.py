"""Tests for challenges/level13_concurrency/ex07_process_pool.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level13_concurrency/test_ex07_process_pool.py -v
"""

import pytest

from challenges.level13_concurrency.ex07_process_pool import (
    count_primes,
    count_primes_parallel,
)

# Tests derived from the challenge rules and edge cases.


@pytest.mark.parametrize(
    "start, stop, expected",
    [
        (0, 0, 0),
        (5, 5, 0),
        (10, 3, 0),
        (-5, 3, 1),
        (25, 26, 0),
        (49, 50, 0),
        (0, 10, 4),
        (10, 20, 4),
        (0, 100, 25),
    ],
)
def test_count_primes_counts_primes_in_half_open_range(start, stop, expected):
    assert count_primes(start, stop) == expected


@pytest.mark.timeout(30)
def test_parallel_prime_counts_for_known_limits_and_worker_counts():
    assert count_primes_parallel(10) == 4
    assert count_primes_parallel(100) == 25
    assert count_primes_parallel(100_000) == 9_592
    assert count_primes_parallel(1_000, workers=1) == 168
    assert count_primes_parallel(5, workers=8) == 2
    for limit, workers in [(3, 2), (97, 7), (500, 3)]:
        assert count_primes_parallel(limit, workers=workers) == count_primes(0, limit)


@pytest.mark.parametrize("limit", [0, 1, 2])
def test_tiny_parallel_limits_have_correct_counts(limit):
    assert count_primes_parallel(limit) == 0


@pytest.mark.timeout(30)
def test_parallel_limit_of_three_counts_only_two_and_three():
    assert count_primes_parallel(3) == 1
    assert count_primes_parallel(3, workers=8) == 1


def test_invalid_limit_and_worker_count_are_rejected():
    with pytest.raises(ValueError):
        count_primes_parallel(-1)
    for workers in [0, -1]:
        with pytest.raises(ValueError):
            count_primes_parallel(10, workers=workers)
