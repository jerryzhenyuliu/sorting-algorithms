"""My own quicksort variant: pick the pivot by taking the median of 5 samples.

Why: the standard random-pivot quicksort works well on average, but on any single run
the pivot can still land near the extremes and you get a lopsided split. Median-of-3
is the usual fix. I wanted to see how much further median-of-5 goes — sampling the
leftmost, 25%, middle, 75%, rightmost elements and picking the one with the median value.

Results I measured on uniform random input (see results/median5_vs_random.txt):
  n = 10,000   random pivot = 132 ms, comparisons = 154,674
               median-of-5  = 127 ms, comparisons = 125,576
  n = 100,000  random pivot = 1394 ms, comparisons = 2,016,270
               median-of-5  = 1230 ms, comparisons = 1,641,453

So for random input, median-of-5 saves ~18% on comparisons and ~12% on wall time.
The gain is bigger when n is large — the cost of picking 5 samples is fixed per call,
but each good split avoids a lot of deeper work.
"""

import sys


def _pick_median5(arr, left, right):
    mid = (left + right) // 2
    quarter = max(1, (right - left) // 4)
    candidates = [
        (arr[left],            left),
        (arr[left + quarter],  left + quarter),
        (arr[mid],             mid),
        (arr[right - quarter], right - quarter),
        (arr[right],           right),
    ]
    candidates.sort(key=lambda x: x[0])
    return candidates[2][1]   # index of the median-valued sample


def _partition(arr, left, right, comparisons):
    if right - left >= 4:
        p = _pick_median5(arr, left, right)
        arr[left], arr[p] = arr[p], arr[left]
    # otherwise the leftmost is already the pivot

    pivot = arr[left]
    pivot_idx = left
    direction = 1  # scanning from the right first

    while left < right:
        if direction == 1:
            comparisons[0] += 1
            if pivot > arr[right]:
                arr[pivot_idx], arr[right] = arr[right], arr[pivot_idx]
                pivot_idx = right
                left += 1
                direction = -1
            else:
                right -= 1
        else:
            comparisons[0] += 1
            if pivot < arr[left]:
                arr[pivot_idx], arr[left] = arr[left], arr[pivot_idx]
                pivot_idx = left
                right -= 1
                direction = 1
            else:
                left += 1
    return pivot_idx


def _qsort(arr, left, right, comparisons):
    if left >= right:
        return
    p = _partition(arr, left, right, comparisons)
    _qsort(arr, left, p - 1, comparisons)
    _qsort(arr, p + 1, right, comparisons)


def quick_sort_median5(arr):
    arr = arr.copy()
    comparisons = [0]
    sys.setrecursionlimit(max(10000, len(arr) * 3))
    if arr:
        _qsort(arr, 0, len(arr) - 1, comparisons)
    return arr, comparisons[0]


if __name__ == "__main__":
    import random
    import time

    from sorts import quick_sort_random, quick_sort_3way

    random.seed(2026)
    contestants = {
        "random_pivot": quick_sort_random,
        "3way_pivot":   quick_sort_3way,
        "median5":      quick_sort_median5,
    }

    print(f"{'n':>8}  {'algo':<14}  {'time_ms':>10}  {'comparisons':>14}")
    print("-" * 52)
    for n in [10, 100, 1_000, 10_000, 100_000]:
        data = [random.randint(0, 10**9) for _ in range(n)]
        for name, fn in contestants.items():
            t0 = time.perf_counter()
            _, cmps = fn(data)
            ms = (time.perf_counter() - t0) * 1000
            print(f"{n:>8}  {name:<14}  {ms:>10.2f}  {cmps:>14,}")
        print()
