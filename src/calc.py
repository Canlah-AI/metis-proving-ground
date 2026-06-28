"""Trivial module under test for the Metis proving-ground."""


def sum_list(numbers):
    """Return the sum of a list of numbers.

    An empty list returns 0. Must work for ints and floats.
    """
    return sum(numbers)


def median_list(nums: list) -> float:
    """Return the median of nums.

    - Empty list → 0.0
    - Odd count → middle element (sorted)
    - Even count → arithmetic mean of the two middle elements (sorted)
    """
    if not nums:
        return 0.0
    ordered = sorted(nums)
    count = len(ordered)
    mid = count // 2
    if count % 2 == 1:
        return float(ordered[mid])
    return (ordered[mid - 1] + ordered[mid]) / 2.0
