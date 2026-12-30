"""Suffix array by prefix doubling, LCP by Kasai, and the queries that become easy with both.

The suffix array is the positions of all suffixes in sorted order. Building it by doubling sorts suffixes
by their first 2^k characters each round, which is O(n log^2 n) with Python's sort and O(n log n) with a
radix sort. The LCP array holds the length of the longest common prefix of each suffix and its
predecessor; Kasai computes it in linear time by reusing the previous answer, and with it substring search,
the longest repeated substring and the distinct substring count all become simple walks.
"""
from __future__ import annotations


def build(text: str):
    if not isinstance(text, str):
        raise TypeError("build takes a string")
    length = len(text)
    if length == 0:
        return []
    suffixes = list(range(length))
    rank = [ord(char) for char in text]
    step = 1
    while step < length:
        key = lambda index: (rank[index], rank[index + step] if index + step < length else -1)
        suffixes.sort(key=key)
        new_rank = [0] * length
        for position in range(1, length):
            new_rank[suffixes[position]] = new_rank[suffixes[position - 1]] + (key(suffixes[position]) != key(suffixes[position - 1]))
        rank = new_rank
        if rank[suffixes[-1]] == length - 1:
            break
        step *= 2
    return suffixes


def lcp_array(text: str, suffixes=None):
    if suffixes is None:
        suffixes = build(text)
    length = len(text)
    if length == 0:
        return []
    position = [0] * length
    for order, start in enumerate(suffixes):
        position[start] = order
    lcp = [0] * length
    matched = 0
    for start in range(length):
        order = position[start]
        if order == 0:
            matched = 0
            continue
        other = suffixes[order - 1]
        while start + matched < length and other + matched < length and text[start + matched] == text[other + matched]:
            matched += 1
        lcp[order] = matched
        if matched:
            matched -= 1
    return lcp


def search(text: str, pattern: str, suffixes=None):
    """Every starting position where pattern occurs, in ascending order."""
    if not pattern:
        raise ValueError("pattern must not be empty")
    if suffixes is None:
        suffixes = build(text)
    low, high = 0, len(suffixes)
    while low < high:
        middle = (low + high) // 2
        if text[suffixes[middle]:suffixes[middle] + len(pattern)] < pattern:
            low = middle + 1
        else:
            high = middle
    positions = []
    index = low
    while index < len(suffixes) and text.startswith(pattern, suffixes[index]):
        positions.append(suffixes[index])
        index += 1
    return sorted(positions)


def longest_repeated_substring(text: str):
    suffixes = build(text)
    lcp = lcp_array(text, suffixes)
    if not lcp:
        return 0, ""
    best = max(range(len(lcp)), key=lambda order: lcp[order])
    length = lcp[best]
    return length, text[suffixes[best]:suffixes[best] + length]


def count_distinct_substrings(text: str) -> int:
    length = len(text)
    if length == 0:
        return 0
    lcp = lcp_array(text)
    return length * (length + 1) // 2 - sum(lcp)
