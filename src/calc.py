"""Trivial module under test for the Metis proving-ground."""


def sum_list(numbers):
    """Return the sum of a list of numbers.

    An empty list returns 0. Must work for ints and floats.
    """
    return sum(numbers)


def mean_list(nums: list) -> float:
    """Return the arithmetic mean of a list of numbers.

    An empty list returns 0.0. Works for ints and floats.
    """
    if not nums:
        return 0.0
    return sum(nums) / len(nums)
