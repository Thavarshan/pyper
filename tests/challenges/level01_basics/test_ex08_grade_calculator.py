"""Tests for challenges/level01_basics/ex08_grade_calculator.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level01_basics/test_ex08_grade_calculator.py -v
"""

import pytest

from challenges.level01_basics.ex08_grade_calculator import letter_grade, average_grade

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "score, expected",
    [(90, "A"), (80, "B"), (70, "C"), (60, "D"), (0, "F"), (100, "A")],
)
def test_grade_thresholds_and_score_extremes(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize(
    "score, expected",
    [(89.9, "B"), (79.9, "C"), (69.9, "D"), (59.9, "F")],
)
def test_scores_just_below_boundaries_fall_to_next_grade(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, -0.01, 100.1])
def test_scores_outside_valid_range_are_rejected(score):
    with pytest.raises(ValueError):
        letter_grade(score)


@pytest.mark.parametrize("score", [0, 60, 70.5, 80, 90, 100])
def test_letter_grade_returns_one_upper_case_letter(score):
    result = letter_grade(score)
    assert isinstance(result, str)
    assert len(result) == 1
    assert result.isupper()


def test_average_grade_uses_the_mean_and_maps_exact_boundary():
    assert average_grade([85, 95]) == "A"
    assert average_grade([90, 80, 70]) == "B"
    assert average_grade([75]) == "C"


def test_average_grade_does_not_round_before_grading():
    assert average_grade([89.5]) == "B"
    assert average_grade([89, 90]) == "B"


@pytest.mark.parametrize("scores", [[0], [60], [100]])
def test_average_grade_returns_one_upper_case_letter(scores):
    result = average_grade(scores)
    assert isinstance(result, str)
    assert len(result) == 1
    assert result.isupper()


def test_average_grade_rejects_empty_list():
    with pytest.raises(ValueError):
        average_grade([])


@pytest.mark.parametrize("scores", [[90, 101], [90, -1], [-0.1], [100.1]])
def test_average_grade_rejects_out_of_range_scores(scores):
    with pytest.raises(ValueError):
        average_grade(scores)


def test_average_grade_does_not_modify_input():
    scores = [75, 85, 95]
    original = scores.copy()
    average_grade(scores)
    assert scores == original


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------
# Imports live inside the tests so the core tests above still run before
# you've added this function.


@pytest.mark.parametrize(
    "scores, expected_counts",
    [
        (
            [95, 90, 85, 80, 75, 70, 65, 60, 55, 0],
            {"A": 2, "B": 2, "C": 2, "D": 2, "F": 2},
        ),
        ([100], {"A": 1}),
        ([59.9], {"F": 1}),
    ],
)
def test_grade_distribution_counts_each_letter(scores, expected_counts):
    from challenges.level01_basics.ex08_grade_calculator import grade_distribution

    result = grade_distribution(scores)
    for letter, count in expected_counts.items():
        assert result[letter] == count
    assert sum(result.values()) == len(scores)
