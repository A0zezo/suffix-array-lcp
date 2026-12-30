# suffix-array-lcp

A suffix array built by prefix doubling, the LCP array by Kasai's linear-time trick, and the queries that
become easy once both exist: substring search by binary search, the longest repeated substring, and the
number of distinct substrings. The suffix array is the positions of all suffixes in sorted order; the LCP
array holds the longest common prefix of each suffix and its predecessor, and with it a repeated substring
is just the largest LCP value.

## Layout

```
suffixarray/arrays.py    build, lcp_array, search, longest_repeated_substring, count_distinct_substrings
tests/test_arrays.py     the banana example, sortedness, LCP by hand, search, repeats, counts, errors
demo.py                  a paragraph, then 240000 characters with timings
```

## Run it

```
python3 -m pytest -q
python3 demo.py
```

## Real output

```
text length 80, suffix array built, first eight entries [9, 53, 39, 15, 69, 19, 73, 48]
  first suffix  ' brown fox jumps over the lazy dog. the '
  last suffix   'zy dog. the lazy dog sleeps. the fox jum'
  lcp array first ten [0, 1, 4, 1, 10, 1, 6, 1, 9, 1]

search
  'the'        at [0, 31, 45, 66]
  'lazy dog'   at [35, 49]
  'fox'        at [16, 70]
  'cat'        at []

longest repeated substring ' the lazy dog' of length 13
distinct substrings 3041 of 3240 total

239942 characters
  build suffix array   1.551 s
  build lcp array      0.181 s
  200 searches         0.061 s, 221892 hits
  200 str.count calls  0.0434 s, 216467 hits
  longest repeated substring of the big text: 68 characters
```

Tests:

```
........                                                                 [100%]
8 passed in 0.01s
```

## What the numbers say

- The two classic checks hold: `banana` gives the suffix array `[5, 3, 1, 0, 4, 2]` and the LCP array
  `[0, 1, 3, 0, 0, 2]`, and 15 distinct substrings out of 21 possible.
- On the paragraph, `the` is found at four positions, `lazy dog` at two, and the longest repeated substring
  is ` the lazy dog` at 13 characters, which is exactly the phrase that appears twice.
- Building the suffix array for 240000 characters takes 1.55 s and the LCP array 0.18 s. The build is the
  O(n log^2 n) doubling with Python's sort, so it is the slow part; Kasai is linear and shows it.
- The 200 searches take 0.061 s and the 200 `str.count` calls 0.043 s, and they return different totals:
  221892 against 216467. That is not a bug in either: `search` reports every starting position, including
  overlapping occurrences, while `str.count` counts non-overlapping ones.

## Limits

- The build is O(n log^2 n) and allocates a rank list per round. A radix sort per round would make it
  O(n log n); a SA-IS implementation would be linear and much faster than this on 240000 characters.
- `search` slices strings for comparison, so each comparison allocates. Comparing by offset with an LCP
  walk would avoid that.
- Everything is in memory, as a Python list of ints: 240000 suffixes is fine, 100 million is not.
- No suffix automaton, no FM-index, no compressed representation. For a large static text, a suffix array
  with a wavelet tree over the LCP is the usual next step.
- `search` raises on an empty pattern instead of returning every position, which is the safer default.
