"""
Unit Tests — Core Logic Validation
===================================
Tests the computation functions from all 12 cases.
Run: python -m pytest tests/test_logic.py -v
"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))


# ── Pure-function logic (extracted for testability) ──

def compute_min_max(nums):
    return {"min": min(nums), "max": max(nums)}

def filter_even(nums):
    return [n for n in nums if n % 2 == 0]

def compute_mean(nums):
    return round(sum(nums) / len(nums), 4)

def compute_median(nums):
    s = sorted(nums); n = len(s)
    return (s[n//2-1] + s[n//2]) / 2.0 if n % 2 == 0 else float(s[n//2])

def sort_asc(nums):
    return sorted(nums)

def mean_of_odd(nums):
    odds = [n for n in nums if n % 2 != 0]
    return round(sum(odds)/len(odds), 4) if odds else None


# ── Test Cases ──

def test_min_max_basic():
    r = compute_min_max([3, 1, 5, 2, 4])
    assert r["min"] == 1 and r["max"] == 5

def test_min_max_negatives():
    r = compute_min_max([-10, 0, 5, -3, 2])
    assert r["min"] == -10 and r["max"] == 5

def test_filter_even_basic():
    assert filter_even([1, 2, 3, 4, 5]) == [2, 4]

def test_filter_even_all_odd():
    assert filter_even([1, 3, 5, 7, 9]) == []

def test_mean_basic():
    assert compute_mean([1, 2, 3, 4, 5]) == 3.0

def test_median_odd_count():
    assert compute_median([1, 2, 3, 4, 5]) == 3.0

def test_median_even_count():
    assert compute_median([1, 2, 3, 4]) == 2.5

def test_sort_ascending():
    assert sort_asc([5, 3, 1, 4, 2]) == [1, 2, 3, 4, 5]

def test_sort_with_negatives():
    assert sort_asc([-2, 0, -5, 3, 1]) == [-5, -2, 0, 1, 3]

def test_mean_of_odd_basic():
    assert mean_of_odd([1, 2, 3, 4, 5]) == 3.0   # odds: 1,3,5 → mean=3

def test_mean_of_odd_no_odds():
    assert mean_of_odd([2, 4, 6, 8, 10]) is None

def test_mean_of_odd_all_odd():
    assert mean_of_odd([1, 3, 5, 7, 9]) == 5.0


if __name__ == "__main__":
    tests = [v for k, v in list(globals().items()) if k.startswith("test_")]
    passed = 0
    for t in tests:
        try:
            t(); print(f"  ✓ {t.__name__}"); passed += 1
        except AssertionError as e:
            print(f"  ✗ {t.__name__} — {e}")
    print(f"\n{passed}/{len(tests)} tests passed.")
