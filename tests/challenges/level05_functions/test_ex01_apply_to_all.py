"""Tests for challenges/level05_functions/ex01_apply_to_all.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level05_functions/test_ex01_apply_to_all.py -v
"""

import pytest

from challenges.level05_functions.ex01_apply_to_all import apply_to_all, keep_if

# Tests derived from the challenge rules and edge cases.

def test_apply_to_all_supports_builtins_named_functions_and_iterables():
    assert apply_to_all(len, ["ab", "c"]) == [2, 1]
    assert apply_to_all(abs, (-1, 2)) == [1, 2]
    assert apply_to_all(str, range(3)) == ["0", "1", "2"]

    def double(value):
        return value * 2

    assert apply_to_all(double, [1, 2, 3]) == [2, 4, 6]


def test_apply_to_all_accepts_empty_input_and_propagates_function_errors():
    assert apply_to_all(abs, []) == []
    with pytest.raises(ValueError):
        apply_to_all(int, ["x"])


def test_keep_if_uses_truthiness_and_preserves_original_items():
    items = ["a", "", "b", 0, 3]
    original = items.copy()
    assert keep_if(lambda value: value, items) == ["a", "b", 3]
    assert keep_if(bool, []) == []
    assert items == original


def test_documented_examples():
    assert apply_to_all(str.upper, ["a", "b"]) == ["A", "B"]
    assert apply_to_all(lambda x: x * x, range(4)) == [0, 1, 4, 9]
    assert keep_if(lambda n: n % 2 == 0, [1, 2, 3, 4]) == [2, 4]
    assert keep_if(str.isdigit, "a1b2") == ["1", "2"]


def test_apply_to_all_accepts_a_lambda_func():
    assert apply_to_all(lambda x: x + 100, [1, 2, 3]) == [101, 102, 103]


@pytest.mark.parametrize(
    "items, expected",
    [
        ((1, 2, 3), [2, 4, 6]),
        (range(3), [0, 2, 4]),
        ("abc", ["aa", "bb", "cc"]),
    ],
)
def test_apply_to_all_always_returns_a_list_for_any_iterable(items, expected):
    result = apply_to_all(lambda x: x * 2, items)
    assert result == expected
    assert isinstance(result, list)


def test_apply_to_all_does_not_mutate_input():
    items = [1, 2, 3]
    original = items.copy()
    apply_to_all(lambda x: x * 10, items)
    assert items == original


def test_keep_if_uses_truthiness_of_non_boolean_predicate_results():
    assert keep_if(lambda s: s, ["a", "", "b"]) == ["a", "b"]
    assert keep_if(lambda n: n, [0, 1, 2]) == [1, 2]
    assert keep_if(lambda x: "yes" if x > 0 else "", [-1, 1, 2]) == [1, 2]
    assert keep_if(lambda x: None if x < 0 else x, [-1, 0, 1]) == [0, 1]


def test_keep_if_returns_a_list_for_any_iterable():
    assert keep_if(bool, (0, 1, 2)) == [1, 2]
    assert keep_if(lambda x: x > 1, range(4)) == [2, 3]


def test_keep_if_exceptions_propagate():
    def boom(value):
        raise RuntimeError("predicate failed")

    with pytest.raises(RuntimeError, match="predicate failed"):
        keep_if(boom, [1, 2, 3])


def test_functions_consume_a_one_shot_iterator_only_once():
    for func in (apply_to_all, keep_if):
        iterator = iter([1, 2, 3])
        result = func(lambda x: x, iterator)
        assert result == [1, 2, 3]
        assert list(iterator) == []


def test_functions_do_not_use_map_or_filter(monkeypatch):
    import builtins

    def forbidden(*args, **kwargs):
        raise AssertionError("map()/filter() must not be used")

    # Restore builtins before pytest formats a failure, otherwise pytest's own
    # traceback machinery (which uses filter/map) raises an internal error.
    with monkeypatch.context() as patch:
        patch.setattr(builtins, "map", forbidden)
        patch.setattr(builtins, "filter", forbidden)
        assert apply_to_all(abs, [-1, 2]) == [1, 2]
        assert keep_if(bool, [0, 1, 2]) == [1, 2]


def test_reduce_all_stretch_goal():
    from challenges.level05_functions.ex01_apply_to_all import reduce_all

    assert reduce_all(lambda acc, x: acc + x, [1, 2, 3], 0) == 6
    assert reduce_all(lambda acc, x: acc * x, [2, 3, 4], 1) == 24
    assert reduce_all(lambda acc, x: acc + x, [], 10) == 10
