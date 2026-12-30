"""Build a suffix array over real text, then search, find repeats, and time it against str.find."""
import random
import time

from suffixarray import build, count_distinct_substrings, lcp_array, longest_repeated_substring, search

text = "the quick brown fox jumps over the lazy dog. the lazy dog sleeps. the fox jumps."
suffixes = build(text)
print(f"text length {len(text)}, suffix array built, first eight entries {suffixes[:8]}")
print(f"  first suffix  {text[suffixes[0]:][:40]!r}")
print(f"  last suffix   {text[suffixes[-1]:][:40]!r}")
print(f"  lcp array first ten {lcp_array(text, suffixes)[:10]}")

print()
print("search")
for pattern in ("the", "lazy dog", "fox", "cat"):
    print(f"  {pattern!r:<12} at {search(text, pattern, suffixes)}")

print()
length, repeated = longest_repeated_substring(text)
print(f"longest repeated substring {repeated!r} of length {length}")
print(f"distinct substrings {count_distinct_substrings(text)} of {len(text) * (len(text) + 1) // 2} total")

rng = random.Random(0)
words = ["alpha", "beta", "gamma", "delta", "epsilon", "zeta"]
big = " ".join(rng.choice(words) for _ in range(40000))
start = time.perf_counter()
big_suffixes = build(big)
build_seconds = time.perf_counter() - start
start = time.perf_counter()
big_lcp = lcp_array(big, big_suffixes)
lcp_seconds = time.perf_counter() - start
patterns = [f"{rng.choice(words)} {rng.choice(words)}" for _ in range(200)]
start = time.perf_counter()
found = sum(len(search(big, pattern, big_suffixes)) for pattern in patterns)
search_seconds = time.perf_counter() - start
start = time.perf_counter()
naive = sum(big.count(pattern) for pattern in patterns)
count_seconds = time.perf_counter() - start
print()
print(f"{len(big)} characters")
print(f"  build suffix array   {build_seconds:.3f} s")
print(f"  build lcp array      {lcp_seconds:.3f} s")
print(f"  200 searches         {search_seconds:.3f} s, {found} hits")
print(f"  200 str.count calls  {count_seconds:.4f} s, {naive} hits")
print(f"  longest repeated substring of the big text: {longest_repeated_substring(big)[0]} characters")
