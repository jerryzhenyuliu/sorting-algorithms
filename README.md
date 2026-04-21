# Sorting Algorithms

Implementations of six classical sorting algorithms in pure Python, with the
same interface so I can compare them easily:

    sort(arr) -> (sorted_list, comparisons_made)

## What's in so far

| algorithm       | file          |
|-----------------|---------------|
| bubble sort     | `sorts.py`    |
| insertion sort  | `sorts.py`    |
| merge sort      | `sorts.py`    |
| quicksort (random pivot) | `sorts.py` |
| quicksort (3-way)        | `sorts.py` |
| counting sort   | `sorts.py`    |

And six input distributions in `data.py`:
random uniform, already sorted, reverse sorted, almost sorted,
many duplicates, block sorted.

Sanity check: `python correctness.py` — confirms all six produce the same
output as Python's built-in `sorted()` across every distribution.

## Still to come

- timing experiments across all (algorithm x distribution x n) combinations
- stability analysis (which sorts preserve the order of equal keys?)
- a custom pivot-selection strategy for quicksort
