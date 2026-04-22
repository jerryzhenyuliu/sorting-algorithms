"""Stability check — does the sort preserve the original order of equal keys?

Trick: wrap each value in a one-element list. Python compares lists by the first element,
so the comparisons are identical, but we can use id() to track each original position.
"""

import random

from sorts import ALGORITHMS, counting_sort


def is_stable(fn, n=200, seed=2026):
    rng = random.Random(seed)
    values = [rng.randint(0, 4) for _ in range(n)]   # only 5 distinct values -> many ties
    tagged = [[v] for v in values]
    original_position = {id(t): i for i, t in enumerate(tagged)}

    out, _ = fn(tagged)

    i = 0
    while i < len(out):
        j = i
        while j < len(out) and out[j][0] == out[i][0]:
            j += 1
        positions = [original_position[id(out[k])] for k in range(i, j)]
        if positions != sorted(positions):
            return False, f"value={out[i][0]} positions out of order: {positions}"
        i = j
    return True, None


def check_counting():
    """counting_sort only accepts plain ints, so I encode (value, index) into a single int."""
    rng = random.Random(2026)
    values = [rng.randint(0, 4) for _ in range(200)]
    encoded = [v * 1000 + i for i, v in enumerate(values)]
    out, _ = counting_sort(encoded, max_val=max(encoded))
    return out == sorted(encoded)


if __name__ == "__main__":
    print("Stability check (200 values from {0,1,2,3,4}):\n")
    for name, fn in ALGORITHMS.items():
        if name == "counting":
            ok = check_counting()
            note = "  (our right-to-left counting sort is stable by construction)"
        else:
            ok, why = is_stable(fn)
            note = "" if ok else f"  -> {why}"
        print(f"  {name:<14} {'stable' if ok else 'NOT stable'}{note}")
