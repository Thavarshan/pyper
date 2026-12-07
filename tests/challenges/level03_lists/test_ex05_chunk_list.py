"""Tests for challenges/level03_lists/ex05_chunk_list.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level03_lists/test_ex05_chunk_list.py -v
"""

import pytest

from challenges.level03_lists.ex05_chunk_list import chunk

# Tests derived from the challenge rules and edge cases.

@pytest.mark.parametrize(
    "items, size, expected",
    [
        ([1, 2, 3, 4, 5, 6, 7], 3, [[1, 2, 3], [4, 5, 6], [7]]),
        (["a", "b", "c", "d"], 2, [["a", "b"], ["c", "d"]]),
        ([1, 2, 3, 4], 2, [[1, 2], [3, 4]]),
        ([1, 2, 3, 4, 5], 2, [[1, 2], [3, 4], [5]]),
        ([1, 2], 5, [[1, 2]]),
        ([1, 2, 3], 1, [[1], [2], [3]]),
        ([1, 2, 3], 3, [[1, 2, 3]]),
        ([0, 0, 0], 2, [[0, 0], [0]]),
        ([], 3, []),
        ([], 5, []),
    ],
)
def test_splits_items_into_chunks_in_original_order(items, size, expected):
    original = items.copy()
    chunks = chunk(items, size)
    assert chunks == expected
    assert chunks is not items
    assert [item for part in chunks for item in part] == items
    assert items == original
    for part in chunks[:-1]:
        assert len(part) == size
    if chunks:
        assert 0 < len(chunks[-1]) <= size


@pytest.mark.parametrize(
    "items, size",
    [([1], 0), ([1], -2), ([], 0), ([], -1), ([1, 2, 3], -1)],
)
def test_nonpositive_chunk_size_is_rejected(items, size):
    with pytest.raises(ValueError):
        chunk(items, size)


def test_chunks_are_independent_from_the_input_list():
    items = [1, 2, 3]
    chunks = chunk(items, 2)
    chunks[0][0] = 99
    assert items == [1, 2, 3]


# ---------------------------------------------------------------------------
# Stretch goals
# ---------------------------------------------------------------------------
# Imports live inside the tests so the core tests above still run before
# you've added these functions.


@pytest.mark.parametrize(
    "items, size, expected",
    [
        ([1, 2, 3, 4, 5, 6, 7], 3, [[1, 2, 3], [4, 5, 6], [7]]),
        ([1, 2, 3, 4], 2, [[1, 2], [3, 4]]),
        ([1, 2], 5, [[1, 2]]),
        ([], 3, []),
    ],
)
def test_iter_chunks_yields_the_same_chunks(items, size, expected):
    from challenges.level03_lists.ex05_chunk_list import iter_chunks

    chunks = iter_chunks(items, size)
    assert iter(chunks) is chunks
    assert list(chunks) == expected


@pytest.mark.parametrize(
    "items, size, fill, expected",
    [
        ([1, 2, 3], 2, 0, [[1, 2], [3, 0]]),
        ([1, 2, 3, 4], 2, 0, [[1, 2], [3, 4]]),
        ([1, 2, 3], 2, -1, [[1, 2], [3, -1]]),
        ([1, 2], 5, 0, [[1, 2, 0, 0, 0]]),
        ([], 3, 0, []),
    ],
)
def test_chunk_fill_pads_only_the_last_chunk(items, size, fill, expected):
    from challenges.level03_lists.ex05_chunk_list import chunk

    assert chunk(items, size, fill=fill) == expected
