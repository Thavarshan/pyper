"""Tests for challenges/level07_recursion/ex04_tower_of_hanoi.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level07_recursion/test_ex04_tower_of_hanoi.py -v
"""

import pytest

from challenges.level07_recursion.ex04_tower_of_hanoi import hanoi

# Tests derived from the challenge rules and edge cases.

def _replay_hanoi(n, moves, source="A", target="C", spare="B"):
    pegs = {
        source: list(range(n, 0, -1)),
        target: [],
        spare: [],
    }
    for from_peg, to_peg in moves:
        assert from_peg in pegs and to_peg in pegs
        assert from_peg != to_peg
        assert pegs[from_peg], "cannot move from an empty peg"
        disc = pegs[from_peg].pop()
        assert not pegs[to_peg] or pegs[to_peg][-1] > disc
        pegs[to_peg].append(disc)
    assert pegs[target] == list(range(n, 0, -1))
    assert pegs[source] == []
    assert pegs[spare] == []


@pytest.mark.parametrize(
    "n, expected",
    [
        (0, []),
        (1, [("A", "C")]),
        (2, [("A", "B"), ("A", "C"), ("B", "C")]),
        (
            3,
            [
                ("A", "C"),
                ("A", "B"),
                ("C", "B"),
                ("A", "C"),
                ("B", "A"),
                ("B", "C"),
                ("A", "C"),
            ],
        ),
    ],
)
def test_hanoi_returns_standard_recursive_move_sequence(n, expected):
    assert hanoi(n) == expected


@pytest.mark.parametrize("n", range(11))
def test_move_count_is_minimal_and_moves_solve_the_puzzle(n):
    moves = hanoi(n)
    assert len(moves) == 2**n - 1
    assert all(
        isinstance(move, tuple)
        and len(move) == 2
        and all(isinstance(peg, str) for peg in move)
        for move in moves
    )
    _replay_hanoi(n, moves)


def test_custom_peg_names_are_used_in_every_move():
    moves = hanoi(1, source="X", target="Y", spare="Z")
    assert moves == [("X", "Y")]
    _replay_hanoi(1, moves, source="X", target="Y", spare="Z")


def test_custom_peg_names_work_for_the_full_recursion():
    moves = hanoi(2, source="X", target="Y", spare="Z")
    assert moves == [("X", "Z"), ("X", "Y"), ("Z", "Y")]
    _replay_hanoi(2, moves, source="X", target="Y", spare="Z")


def test_zero_discs_with_custom_peg_names_is_still_empty():
    assert hanoi(0, source="X", target="Y", spare="Z") == []


def test_invalid_disc_counts_are_rejected():
    with pytest.raises(ValueError):
        hanoi(-1)
    with pytest.raises(TypeError):
        hanoi(2.0)


@pytest.mark.parametrize(
    "source, target, spare",
    [
        ("A", "A", "B"),
        ("A", "B", "A"),
        ("A", "B", "B"),
    ],
)
def test_duplicate_peg_names_are_rejected(source, target, spare):
    with pytest.raises(ValueError):
        hanoi(2, source, target, spare)
