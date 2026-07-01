"""Text utility helpers for the Metis proving-ground."""

VOWELS = frozenset("aeiou")


def count_vowels(s: str) -> int:
    """Return the number of vowels (a, e, i, o, u) in a string.

    Counting is case-insensitive. Non-alphabetic characters are ignored.
    An empty string returns 0.
    """
    return sum(1 for ch in s.lower() if ch in VOWELS)
