"""Tests for challenges/level05_functions/ex05_make_counter.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level05_functions/test_ex05_make_counter.py -v
"""

import pytest

from challenges.level05_functions.ex05_make_counter import make_counter, make_accumulator

# Tests derived from the challenge rules and edge cases.

def test_counter_returns_start_then_adds_step_on_each_call():
    counter = make_counter()
    assert [counter(), counter(), counter()] == [0, 1, 2]

    custom = make_counter(start=7)
    assert [custom(), custom()] == [7, 8]


def test_counter_supports_negative_zero_and_fractional_steps():
    descending = make_counter(3, -1)
    assert [descending() for _ in range(4)] == [3, 2, 1, 0]
    constant = make_counter(4, 0)
    assert [constant() for _ in range(3)] == [4, 4, 4]
    half_steps = make_counter(0, 0.5)
    assert [half_steps() for _ in range(3)] == [0, 0.5, 1.0]


def test_counters_are_independent_and_callable():
    left, right = make_counter(), make_counter(10)
    assert callable(left)
    assert left() == 0
    assert right() == 10
    assert left() == 1


def test_accumulator_returns_updated_total_for_each_amount():
    accumulator = make_accumulator(10)
    assert accumulator(5) == 15
    assert accumulator(-2) == 13
    assert make_accumulator()(-1.5) == pytest.approx(-1.5)


def test_counter_documented_start_and_step_example():
    counter = make_counter(start=10, step=5)
    assert [counter(), counter(), counter()] == [10, 15, 20]


def test_counter_first_call_returns_exactly_start():
    assert make_counter(7)() == 7
    assert make_counter(-4, 2)() == -4


def test_counter_keeps_working_after_many_calls():
    counter = make_counter()
    values = [counter() for _ in range(100)]
    assert values[0] == 0
    assert values[-1] == 99
    assert values == list(range(100))


def test_counter_returned_function_takes_no_arguments():
    counter = make_counter()
    with pytest.raises(TypeError):
        counter(1)


def test_accumulator_first_call_is_initial_plus_amount():
    assert make_accumulator(10)(5) == 15
    assert make_accumulator()(10) == 10


def test_accumulators_are_independent_and_keep_working():
    first = make_accumulator()
    second = make_accumulator(100)
    assert first(10) == 10
    assert first(5) == 15
    assert second(3) == 103
    assert first(0) == 15
    assert second(-3) == 100


def test_accumulator_requires_exactly_one_argument():
    accumulator = make_accumulator()
    with pytest.raises(TypeError):
        accumulator()
    with pytest.raises(TypeError):
        accumulator(1, 2)


def test_accumulator_supports_float_amounts():
    accumulator = make_accumulator(0)
    assert accumulator(0.5) == pytest.approx(0.5)
    assert accumulator(0.25) == pytest.approx(0.75)
