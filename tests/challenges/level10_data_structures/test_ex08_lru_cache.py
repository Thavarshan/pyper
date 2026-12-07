"""Tests for challenges/level10_data_structures/ex08_lru_cache.py

Tests for the challenge behavior and documented edge cases.

Run just this file:
    pytest tests/challenges/level10_data_structures/test_ex08_lru_cache.py -v
"""

import pytest

from challenges.level10_data_structures.ex08_lru_cache import LRUCache

# Tests derived from the challenge rules and edge cases.

def test_missing_key_returns_minus_one():
    assert LRUCache(2).get(1) == -1


def test_documented_walkthrough_evicts_in_lru_order():
    cache = LRUCache(2)
    assert cache.put(1, 1) is None
    assert cache.put(2, 2) is None
    assert cache.get(1) == 1
    cache.put(3, 3)
    assert cache.get(2) == -1
    cache.put(4, 4)
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4
    assert len(cache) == 2


def test_capacity_one_evicts_old_key_when_a_new_key_is_added():
    cache = LRUCache(1)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == -1
    assert cache.get(2) == 2
    assert len(cache) == 1


def test_capacity_one_update_keeps_the_same_key():
    cache = LRUCache(1)
    cache.put(1, 1)
    cache.put(1, 2)
    assert len(cache) == 1
    assert cache.get(1) == 2


def test_updating_existing_key_changes_value_and_refreshes_recency():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)
    cache.put(3, 3)
    assert cache.get(1) == 10
    assert cache.get(2) == -1
    assert len(cache) == 2


def test_updating_existing_key_does_not_evict_or_change_length():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    cache.put(1, 10)
    assert len(cache) == 2
    assert cache.get(1) == 10
    assert cache.get(2) == 2


def test_get_refreshes_key_before_the_next_eviction():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)
    assert cache.get(1) == 1
    assert cache.get(2) == -1
    assert cache.get(3) == 3


def test_get_miss_does_not_change_recency_order():
    cache = LRUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(99) == -1
    cache.put(3, 3)
    assert cache.get(1) == -1
    assert cache.get(2) == 2
    assert cache.get(3) == 3


def test_put_returns_none_and_zero_is_a_stored_value_not_a_miss():
    cache = LRUCache(2)
    assert cache.put(1, 0) is None
    assert cache.get(1) == 0
    assert cache.get(2) == -1


def test_length_never_exceeds_capacity_and_zero_capacity_is_invalid():
    cache = LRUCache(2)
    for key in range(10):
        cache.put(key, key)
        assert len(cache) <= 2
    with pytest.raises(ValueError):
        LRUCache(0)
    with pytest.raises(ValueError):
        LRUCache(-1)


def test_stretch_peek_does_not_update_recency_when_available():
    cache = LRUCache(2)
    if not hasattr(cache, "peek"):
        pytest.skip("optional stretch goal peek is not implemented")

    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.peek(1) == 1
    cache.put(3, 3)
    assert cache.get(1) == -1
    assert cache.get(2) == 2
    assert cache.get(3) == 3


def test_stretch_lfu_cache_when_available():
    try:
        from challenges.level10_data_structures.ex08_lru_cache import LFUCache
    except ImportError:
        pytest.skip("optional stretch goal LFUCache is not implemented")

    cache = LFUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    assert cache.get(1) == 1
    cache.put(3, 3)
    assert cache.get(2) == -1
    assert cache.get(1) == 1
    assert cache.get(3) == 3
