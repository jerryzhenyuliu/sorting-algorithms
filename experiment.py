"""Measure sorting time across six algorithms and six input distributions.

I ran 7 timed runs (plus one warm-up) and kept the median. Output goes to results.csv.
"""

import csv
import os
import statistics
import time

from sorts import ALGORITHMS, SLOW, counting_sort
from data import DISTRIBUTIONS

SEED = 2026
RUNS = 7

N_SIZES_SLOW = [1000, 2000, 5000, 10000]
N_SIZES_FAST = [1000, 2000, 5000, 10000, 20000, 50000, 100000]

OUT = os.path.join(os.path.dirname(__file__), "results", "times.csv")


def time_one(fn, arr):
    fn(arr.copy())  # warm-up, discarded
    samples = []
    last_cmps = 0
    for _ in range(RUNS):
        t0 = time.perf_counter()
        _, cmps = fn(arr.copy())
        samples.append((time.perf_counter() - t0) * 1000)
        last_cmps = cmps
    return statistics.median(samples), last_cmps


def run():
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    rows = []
    all_n = sorted(set(N_SIZES_SLOW) | set(N_SIZES_FAST))

    for dist_name, dist_fn in DISTRIBUTIONS.items():
        print(f"\n--- {dist_name} ---")
        for n in all_n:
            arr = dist_fn(n, SEED)
            for algo_name, algo_fn in ALGORITHMS.items():
                if algo_name in SLOW and n > max(N_SIZES_SLOW):
                    continue
                if algo_name == "counting":
                    mv = max(arr)
                    fn = lambda a, mv=mv: counting_sort(a, max_val=mv)
                else:
                    fn = algo_fn
                ms, cmps = time_one(fn, arr)
                rows.append([algo_name, n, dist_name, f"{ms:.3f}", cmps])
                print(f"  {algo_name:<13} n={n:>7}  {ms:>9.2f} ms  cmps={cmps:>11}")

    with open(OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["algorithm", "n", "distribution", "time_ms", "comparisons"])
        w.writerows(rows)
    print(f"\nSaved {len(rows)} rows to {OUT}")


if __name__ == "__main__":
    run()
