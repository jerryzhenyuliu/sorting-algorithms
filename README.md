# Sorting Algorithms

Six classical sorting algorithms in pure Python, with the same interface:

    sort(arr) -> (sorted_list, comparisons_made)

## What's inside now

- **sorts.py** — the six algorithms
- **data.py** — six input distributions (random, sorted, reversed, almost-sorted, duplicates, block-sorted)
- **correctness.py** — sanity check all sorts match Python's built-in `sorted()`
- **stability.py** — checks which sorts preserve the original order of equal keys
- **experiment.py** — measures time (median of 7 runs) and comparison counts, saves to `results/times.csv`
- **plot_results.py** — charts from that CSV

## Headlines from the first experiment

At `n = 10,000` on uniform random input:

| algorithm | time     |
|-----------|----------|
| bubble    | ~10,840 ms |
| insertion |  ~4,344 ms |
| merge     |      ~33 ms |
| quick     |      ~45 ms |
| counting  |      ~28 ms |

The O(n log n) vs O(n^2) gap is enormous once you get past a few thousand
elements.

## Still to come

- A custom pivot-selection strategy I want to try: median-of-5 sampling.
- Written-up notes comparing what I actually observed.
