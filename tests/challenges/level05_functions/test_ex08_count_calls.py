"""Tests for challenges/level05_functions/ex08_count_calls.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level05_functions/test_ex08_count_calls.py -v
"""

import pytest

from challenges.level05_functions.ex08_count_calls import count_calls, repeat

# Tests derived from the challenge rules and edge cases.

def test_count_calls_starts_at_zero_forwards_arguments_and_tracks_calls():
    @count_calls
    def add(a, b=0):
        return a + b

    assert add.calls == 0
    assert add(1, b=2) == 3
    assert add.calls == 1


def test_decorated_functions_keep_independent_counts_and_count_failures():
    @count_calls
    def first():
        return "first"

    @count_calls
    def failing():
        raise ValueError("failed")

    first()
    assert first.calls == 1
    with pytest.raises(ValueError, match="failed"):
        failing()
    assert failing.calls == 1
    assert first.calls == 1


def test_repeat_returns_each_result_and_repeats_side_effects():
    effects = []

    @repeat(3)
    def record(value):
        effects.append(value)
        return len(effects)

    assert record("x") == [1, 2, 3]
    assert effects == ["x", "x", "x"]


def test_repeat_zero_never_calls_function():
    calls = []

    @repeat(0)
    def record():
        calls.append(True)
        return 1

    assert record() == []
    assert calls == []


def test_repeat_rejects_invalid_counts_before_decorating():
    for times, error in [(-1, ValueError), ("3", TypeError), (2.0, TypeError), (True, TypeError)]:
        with pytest.raises(error):
            repeat(times)


def test_stacked_decorators_count_outer_calls_once_each():
    @count_calls
    @repeat(2)
    def value():
        return 7

    assert value() == [7, 7]
    assert value.calls == 1


def test_count_calls_increments_on_every_call_in_order():
    @count_calls
    def add(a, b=0):
        return a + b

    assert add.calls == 0
    assert add(1, b=2) == 3
    assert add(5) == 5
    assert add(6) == 6
    assert add.calls == 3


def test_count_calls_returns_func_result_and_preserves_metadata():
    @count_calls
    def named(value):
        """named docstring"""
        return value * 2

    assert named(3) == 6
    assert named.__name__ == "named"
    assert named.__doc__ == "named docstring"


@pytest.mark.parametrize("times, expected", [(1, [1]), (2, [1, 1]), (4, [1, 1, 1, 1])])
def test_repeat_returns_a_list_with_one_result_per_call(times, expected):
    @repeat(times)
    def one():
        return 1

    assert one() == expected


def test_repeat_forwards_positional_and_keyword_arguments():
    @repeat(3)
    def add(a, b=0):
        return a + b

    assert add(1, b=2) == [3, 3, 3]


def test_repeat_preserves_metadata():
    @repeat(2)
    def named():
        """named docstring"""
        return 1

    assert named.__name__ == "named"
    assert named.__doc__ == "named docstring"


def test_count_calls_reset_stretch_goal():
    @count_calls
    def value():
        return 1

    value()
    value()
    assert value.calls == 2
    value.reset()
    assert value.calls == 0


def test_retry_stretch_goal_retries_until_success():
    from challenges.level05_functions.ex08_count_calls import retry

    attempts = []

    @retry(3)
    def flaky():
        attempts.append(1)
        if len(attempts) < 3:
            raise ValueError("not yet")
        return "ok"

    assert flaky() == "ok"
    assert len(attempts) == 3


def test_retry_stretch_goal_raises_after_exhausting_attempts():
    from challenges.level05_functions.ex08_count_calls import retry

    attempts = []

    @retry(2)
    def always_fails():
        attempts.append(1)
        raise ValueError("nope")

    with pytest.raises(ValueError, match="nope"):
        always_fails()
    assert len(attempts) == 2
