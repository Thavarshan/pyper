"""Tests for challenges/level05_functions/ex02_comprehensions.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level05_functions/test_ex02_comprehensions.py -v
"""

import pytest

from challenges.level05_functions.ex02_comprehensions import (
    squares_of_evens,
    word_lengths,
    unique_first_letters,
    flatten_matrix,
    transpose,
)

# Tests derived from the challenge rules and edge cases.

def test_comprehensions_handle_empty_inputs():
    assert squares_of_evens([]) == []
    assert word_lengths([]) == {}
    assert unique_first_letters([]) == set()
    assert flatten_matrix([]) == []
    assert transpose([]) == []


def test_squares_words_and_first_letters_follow_their_rules():
    assert squares_of_evens([1, 2, 3, 4, -6, 0]) == [4, 16, 36, 0]
    assert word_lengths(["hi", "there", "hi", ""]) == {"hi": 2, "there": 5, "": 0}
    assert unique_first_letters(["Apple", "avocado", "banana", "", "A"]) == {"a", "b"}


def test_flatten_matrix_preserves_row_order_and_flattens_one_level():
    assert flatten_matrix([[1, 2], [], [3], [4, 5]]) == [1, 2, 3, 4, 5]


def test_transpose_handles_rectangular_square_and_zero_column_matrices():
    assert transpose([[1, 2, 3]]) == [[1], [2], [3]]
    assert transpose([[1, 2], [3, 4]]) == [[1, 3], [2, 4]]
    assert transpose([[], []]) == []


def test_transposing_twice_restores_a_square_matrix():
    matrix = [[1, 2], [3, 4]]
    assert transpose(transpose(matrix)) == matrix


def test_transpose_rejects_ragged_rows():
    with pytest.raises(ValueError):
        transpose([[1, 2], [3]])


def test_comprehension_functions_do_not_modify_inputs():
    nums, words, matrix = [1, 2, 3], ["Ada", "Bob"], [[1, 2], [3, 4]]
    snapshots = nums.copy(), words.copy(), [row.copy() for row in matrix]
    squares_of_evens(nums)
    word_lengths(words)
    unique_first_letters(words)
    flatten_matrix(matrix)
    transpose(matrix)
    assert (nums, words, matrix) == snapshots


def test_documented_examples():
    assert squares_of_evens([1, 2, 3, 4, -6]) == [4, 16, 36]
    assert word_lengths(["hi", "there", "hi"]) == {"hi": 2, "there": 5}
    assert unique_first_letters(["Apple", "avocado", "banana", ""]) == {"a", "b"}
    assert flatten_matrix([[1, 2], [3], []]) == [1, 2, 3]
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    with pytest.raises(ValueError):
        transpose([[1, 2], [3]])


def test_squares_of_evens_handles_zero_and_negative_evens():
    assert squares_of_evens([0, -2]) == [0, 4]
    assert squares_of_evens([-1, -3, 5]) == []


def test_word_lengths_collapses_repeated_words_and_measures_empty_string():
    assert word_lengths(["hi", "there", "hi"]) == {"hi": 2, "there": 5}
    assert word_lengths([""]) == {"": 0}


def test_unique_first_letters_lowercases_and_skips_empty_strings():
    assert unique_first_letters(["A", "a"]) == {"a"}
    assert unique_first_letters(["", ""]) == set()


def test_flatten_matrix_handles_empty_rows_in_the_middle_and_ragged_rows():
    assert flatten_matrix([[1], [], [2]]) == [1, 2]
    assert flatten_matrix([[1, 2, 3], [4], [], [5, 6]]) == [1, 2, 3, 4, 5, 6]


def test_transpose_returns_lists_not_tuples():
    result = transpose([[1, 2], [3, 4]])
    assert all(isinstance(row, list) for row in result)
    assert result == [[1, 3], [2, 4]]


def test_transpose_of_non_square_rectangular_matrix():
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert transpose([[1, 2], [3, 4], [5, 6]]) == [[1, 3, 5], [2, 4, 6]]


def test_transpose_rejects_ragged_rows_of_various_shapes():
    with pytest.raises(ValueError):
        transpose([[1, 2, 3], [4, 5]])
    with pytest.raises(ValueError):
        transpose([[1], [2, 3]])


def test_flatten_deep_stretch_goal():
    from challenges.level05_functions.ex02_comprehensions import flatten_deep

    assert flatten_deep([1, [2, [3]]]) == [1, 2, 3]
    assert flatten_deep([]) == []
    assert flatten_deep([[[1]], 2, [3, [4, 5]]]) == [1, 2, 3, 4, 5]
