import pytest

from suffixarray import build, count_distinct_substrings, lcp_array, longest_repeated_substring, search


def test_suffix_array_of_banana():
    assert build("banana") == [5, 3, 1, 0, 4, 2]


def test_suffix_array_is_a_permutation_and_sorted():
    text = "mississippi"
    suffixes = build(text)
    assert sorted(suffixes) == list(range(len(text)))
    ordered = [text[index:] for index in suffixes]
    assert ordered == sorted(ordered)


def test_lcp_by_hand():
    text = "banana"
    suffixes = build(text)
    assert lcp_array(text, suffixes) == [0, 1, 3, 0, 0, 2]


def test_search_finds_every_occurrence():
    text = "mississippi"
    assert search(text, "issi") == [1, 4]
    assert search(text, "ss") == [2, 5]
    assert search(text, "ppi") == [8]
    assert search(text, "zzz") == []
    assert search(text, "m") == [0]


def test_longest_repeated_substring():
    assert longest_repeated_substring("banana") == (3, "ana")
    assert longest_repeated_substring("abcde") == (0, "")


def test_distinct_substring_count():
    assert count_distinct_substrings("banana") == 15
    assert count_distinct_substrings("aaaa") == 4
    assert count_distinct_substrings("") == 0


def test_empty_and_single_character():
    assert build("") == []
    assert lcp_array("") == []
    assert build("a") == [0]
    assert search("a", "a") == [0]


def test_validation():
    with pytest.raises(TypeError):
        build(b"bytes")
    with pytest.raises(ValueError):
        search("abc", "")
