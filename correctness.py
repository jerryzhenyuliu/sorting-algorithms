"""Run this first — sanity check that all sorts actually sort correctly."""

from sorts import ALGORITHMS, counting_sort
from data import DISTRIBUTIONS


def check_all(sizes=(10, 100, 1000), seed=2026):
    fails = 0
    for n in sizes:
        for dist_name, dist_fn in DISTRIBUTIONS.items():
            arr = dist_fn(n, seed)
            expected = sorted(arr)
            for algo_name, algo_fn in ALGORITHMS.items():
                if algo_name == "counting":
                    top = max(arr) if arr else 0
                    if top > 10**6:      # counting sort can't handle a 10^9 value range
                        continue
                    out, _ = counting_sort(arr, max_val=top)
                else:
                    out, _ = algo_fn(arr)
                if out != expected:
                    print(f"FAIL {algo_name} on n={n} {dist_name}")
                    fails += 1
    if not fails:
        print(f"All 6 algorithms correct on {len(sizes) * len(DISTRIBUTIONS)} configurations.")
    return fails == 0


if __name__ == "__main__":
    check_all()
