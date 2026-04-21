"""Six sorting algorithms, same interface: sort(arr) -> (sorted_list, comparisons)."""

import random
import sys


def bubble_sort(arr):
    arr = arr.copy()
    n = len(arr)
    comparisons = 0
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            comparisons += 1
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr, comparisons


def insertion_sort(arr):
    arr = arr.copy()
    comparisons = 0
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if arr[j] > key:
                arr[j + 1] = arr[j]
                j -= 1
            else:
                break
        arr[j + 1] = key
    return arr, comparisons


def merge_sort(arr):
    comparisons = [0]

    def merge(left, right):
        out = []
        i = j = 0
        while i < len(left) and j < len(right):
            comparisons[0] += 1
            if left[i] <= right[j]:
                out.append(left[i]); i += 1
            else:
                out.append(right[j]); j += 1
        out.extend(left[i:])
        out.extend(right[j:])
        return out

    def sort(a):
        if len(a) <= 1:
            return a
        mid = len(a) // 2
        return merge(sort(a[:mid]), sort(a[mid:]))

    return sort(arr.copy()), comparisons[0]


def quick_sort_random(arr):
    arr = arr.copy()
    comparisons = [0]
    sys.setrecursionlimit(max(10000, len(arr) * 3))

    def partition(a, lo, hi):
        p = random.randint(lo, hi)
        a[p], a[hi] = a[hi], a[p]
        pivot = a[hi]
        i = lo - 1
        for j in range(lo, hi):
            comparisons[0] += 1
            if a[j] <= pivot:
                i += 1
                a[i], a[j] = a[j], a[i]
        a[i + 1], a[hi] = a[hi], a[i + 1]
        return i + 1

    def qsort(a, lo, hi):
        if lo < hi:
            p = partition(a, lo, hi)
            qsort(a, lo, p - 1)
            qsort(a, p + 1, hi)

    if arr:
        qsort(arr, 0, len(arr) - 1)
    return arr, comparisons[0]


def quick_sort_3way(arr):
    """Dutch flag partition: < pivot | == pivot | > pivot. Great when there are many duplicates."""
    arr = arr.copy()
    comparisons = [0]
    sys.setrecursionlimit(max(10000, len(arr) * 3))

    def qsort3(a, lo, hi):
        if lo >= hi:
            return
        p = random.randint(lo, hi)
        a[lo], a[p] = a[p], a[lo]
        pivot = a[lo]
        lt, gt, i = lo, hi, lo + 1
        while i <= gt:
            comparisons[0] += 1
            if a[i] < pivot:
                a[lt], a[i] = a[i], a[lt]
                lt += 1; i += 1
            elif a[i] > pivot:
                a[i], a[gt] = a[gt], a[i]
                gt -= 1
            else:
                i += 1
        qsort3(a, lo, lt - 1)
        qsort3(a, gt + 1, hi)

    if arr:
        qsort3(arr, 0, len(arr) - 1)
    return arr, comparisons[0]


def counting_sort(arr, max_val=None):
    """Non-comparison sort — only works for non-negative integers with a known upper bound."""
    arr = arr.copy()
    if not arr:
        return arr, 0
    if max_val is None:
        max_val = max(arr)

    count = [0] * (max_val + 1)
    for v in arr:
        count[v] += 1
    for i in range(1, max_val + 1):
        count[i] += count[i - 1]

    out = [0] * len(arr)
    for v in reversed(arr):        # fill right-to-left so equal keys keep their order
        out[count[v] - 1] = v
        count[v] -= 1
    return out, 0


ALGORITHMS = {
    "bubble":       bubble_sort,
    "insertion":    insertion_sort,
    "merge":        merge_sort,
    "quick_random": quick_sort_random,
    "quick_3way":   quick_sort_3way,
    "counting":     counting_sort,
}

SLOW = {"bubble", "insertion"}


if __name__ == "__main__":
    random.seed(2026)
    test = [random.randint(0, 50) for _ in range(15)]
    expected = sorted(test)
    print(f"Input:    {test}")
    print(f"Expected: {expected}\n")
    for name, fn in ALGORITHMS.items():
        res, cmps = (fn(test, max_val=50) if name == "counting" else fn(test))
        mark = "OK" if res == expected else "WRONG"
        print(f"  {name:<14} [{mark}]  comparisons = {cmps}")
