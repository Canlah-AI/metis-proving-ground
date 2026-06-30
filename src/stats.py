"""Statistics helpers for the Metis proving-ground."""

from collections import Counter


def freq_count(nums: list) -> dict:
    """Count occurrences of each value in ``nums``.

    Returns a plain ``dict`` mapping each distinct value to the number of
    times it appears. An empty list returns an empty dict. Works for any
    hashable values, including negatives and zero.
    """
    return dict(Counter(nums))
