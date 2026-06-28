import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from calc import sum_list


def test_empty():
    assert sum_list([]) == 0


def test_ints():
    assert sum_list([1, 2, 3]) == 6


def test_floats():
    assert sum_list([0.5, 1.5]) == 2.0


def test_negatives():
    assert sum_list([-2, 2, -3]) == -3
