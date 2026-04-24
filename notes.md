# What I actually found

After I got all six sorts working and timed them on six different input distributions,
these were the things that genuinely surprised me.

## 1. The O(n log n) gap is enormous in practice

At n = 10,000 uniform random data:

| algorithm | time    | comparisons |
|-----------|---------|-------------|
| bubble    | 10,840 ms | 49,991,840 |
| insertion |  4,344 ms | 25,059,528 |
| merge     |     33 ms |    120,370 |
| quick     |     45 ms |    150,539 |
| counting  |     28 ms |          0 |

Bubble sort is literally 300+ times slower than merge sort. I knew
O(n log n) was "better" on paper, but seeing an interactive three-minute
gap for a ten-thousand-element array made the complexity classes feel real.

## 2. Bubble sort has one superpower: an already-sorted array

On already-sorted input, bubble sort with the "did-I-swap" early-termination
trick does a single pass — literally one sweep of O(n) comparisons and exits.
The code I wrote for bubble happens to be the best sort for that one specific
input. Whenever someone says "bubble sort is useless", this is the counterexample.

## 3. Many duplicates are the killer test for quicksort

Random-pivot quicksort's time stays the same on `[0..9]` data with n=10,000
(all values from 10 options), but 3-way partition is noticeably faster because
it throws every duplicate into the "equal to pivot" bucket in one pass.
On all-equal input, 3-way is O(n) where normal quicksort is O(n²).

## 4. Counting sort is not always fastest even when it could be used

At n = 10, counting sort was slower than everything else because the allocation
of the count array (`[0] * (max_val + 1)`) dominates. Counting sort only wins
when n is large **and** the value range k is small. At k = 1,000,000 it
starts running out of memory before it runs out of time.

## 5. My median-of-5 quicksort

I tried to improve on random-pivot quicksort by always sampling five
positions (left, 25%, middle, 75%, right) and using the median as the pivot.

The intuition: a random pivot can still be unlucky — every once in a while
it lands near the extreme and produces a 1/(n-1) split. If I sample five
points and take the median, the pivot is much more likely to be close to
the true median, which gives balanced recursion.

Result at n = 100,000 random input:

| version       | time      | comparisons |
|---------------|-----------|-------------|
| random pivot  | 1394.4 ms | 2,016,270   |
| median-of-5   | 1229.9 ms | 1,641,453   |

~18% fewer comparisons, ~12% faster. The sampling cost is fixed per call
(O(1)) so it doesn't change the asymptotic complexity, but the balanced
splits compound in the deeper recursion levels.

This is the same idea real libraries use — CPython's `list.sort()` is
Timsort, but Java's primitive sort uses a dual-pivot quicksort that also
picks pivots carefully. My version is amateur compared to those, but the
pattern ("pay a small fixed cost per call to reduce variance") is the same.

## 6. What I would do next

- Time against Python's built-in `sorted()` so I can see what a
  properly-optimized Timsort gets me.
- Try introsort: run quicksort normally but switch to heapsort when
  recursion depth exceeds log₂(n). That would kill the worst case.
- Test on strings, not just integers — the comparison cost is different
  and counting sort no longer applies.
