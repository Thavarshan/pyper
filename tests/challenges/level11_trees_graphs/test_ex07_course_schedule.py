"""Tests for challenges/level11_trees_graphs/ex07_course_schedule.py

Tests for the challenge behavior and documented edge cases.

find_order may return ANY valid order, so check properties of the result
rather than comparing with one exact list (see the helper below).

Run just this file:
    pytest tests/challenges/level11_trees_graphs/test_ex07_course_schedule.py -v
"""

import copy

import pytest

from challenges.level11_trees_graphs.ex07_course_schedule import can_finish, find_order

# Tests derived from the challenge rules and edge cases.

def _assert_order_satisfies_prerequisites(order, num_courses, prerequisites):
    assert sorted(order) == list(range(num_courses))
    positions = {course: index for index, course in enumerate(order)}
    assert all(positions[prerequisite] < positions[course] for course, prerequisite in prerequisites)


def test_no_prerequisites_and_simple_chain_have_valid_course_orders():
    assert can_finish(3, []) is True
    order = find_order(3, [])
    _assert_order_satisfies_prerequisites(order, 3, [])
    chain = [[1, 0], [2, 1], [3, 2]]
    assert can_finish(4, chain) is True
    assert find_order(4, chain) == [0, 1, 2, 3]


def test_single_course_and_disconnected_components_are_feasible():
    assert can_finish(1, []) is True
    assert find_order(1, []) == [0]
    prerequisites = [[1, 0], [3, 2]]
    assert can_finish(5, prerequisites) is True
    _assert_order_satisfies_prerequisites(find_order(5, prerequisites), 5, prerequisites)


def test_prerequisites_are_not_mutated():
    prerequisites = [[1, 0], [2, 1], [3, 2]]
    snapshot = copy.deepcopy(prerequisites)
    assert can_finish(4, prerequisites) is True
    assert prerequisites == snapshot
    find_order(4, prerequisites)
    assert prerequisites == snapshot


@pytest.mark.parametrize(
    "num_courses, prerequisites",
    [
        (2, [[1, 0], [0, 1]]),
        (3, [[1, 0], [2, 1], [0, 2]]),
        (1, [[0, 0]]),
        (4, [[1, 0], [3, 2], [2, 3]]),
    ],
)
def test_cycles_make_schedule_impossible(num_courses, prerequisites):
    assert can_finish(num_courses, prerequisites) is False
    assert find_order(num_courses, prerequisites) == []


def test_diamond_dependencies_produce_a_valid_order():
    prerequisites = [[1, 0], [2, 0], [3, 1], [3, 2]]
    assert can_finish(4, prerequisites) is True
    _assert_order_satisfies_prerequisites(find_order(4, prerequisites), 4, prerequisites)


def test_zero_courses_have_empty_valid_schedule():
    assert can_finish(0, []) is True
    assert find_order(0, []) == []


@pytest.mark.parametrize("prerequisites", [[[2, 0]], [[-1, 0]], [[0, 2]], [[0, -1]]])
def test_out_of_range_course_indices_are_rejected(prerequisites):
    with pytest.raises(ValueError):
        can_finish(2, prerequisites)
    with pytest.raises(ValueError):
        find_order(2, prerequisites)
