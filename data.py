"""Six input distributions. Same random seed so results are reproducible."""

import random

SEED = 2026


def random_uniform(n, seed=SEED):
    rng = random.Random(seed)
    return [rng.randint(0, 10**9) for _ in range(n)]


def already_sorted(n, seed=SEED):
    return list(range(n))


def reverse_sorted(n, seed=SEED):
    return list(range(n - 1, -1, -1))


def almost_sorted(n, swap_fraction=0.05, seed=SEED):
    arr = list(range(n))
    rng = random.Random(seed)
    for _ in range(max(1, int(n * swap_fraction))):
        i = rng.randint(0, n - 1)
        j = rng.randint(0, n - 1)
        arr[i], arr[j] = arr[j], arr[i]
    return arr


def many_duplicates(n, seed=SEED):
    """Values only from 0..9, so on average each value repeats n/10 times."""
    rng = random.Random(seed)
    return [rng.randint(0, 9) for _ in range(n)]


def block_sorted(n, num_blocks=10, seed=SEED):
    """Split into sorted blocks then shuffle the blocks — imagine concatenating daily logs."""
    rng = random.Random(seed)
    blocks = []
    size = n // num_blocks
    for i in range(num_blocks):
        start = i * size
        end = start + size if i < num_blocks - 1 else n
        blocks.append(list(range(start, end)))
    rng.shuffle(blocks)
    flat = []
    for b in blocks:
        flat.extend(b)
    return flat


DISTRIBUTIONS = {
    "random":       random_uniform,
    "sorted":       already_sorted,
    "reversed":     reverse_sorted,
    "almost":       almost_sorted,
    "duplicates":   many_duplicates,
    "blocks":       block_sorted,
}


if __name__ == "__main__":
    for name, fn in DISTRIBUTIONS.items():
        print(f"{name:<12}: {fn(12)}")
