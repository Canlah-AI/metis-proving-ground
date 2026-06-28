"""String utilities for the Metis proving-ground."""


def reverse_words(s: str) -> str:
    """Reverse the order of words in ``s``.

    Splits on whitespace, reverses the resulting word list, and joins the
    words back together with a single space. Runs of whitespace are
    normalized to single spaces. An empty (or all-whitespace) string returns
    ``""``; a single word is returned unchanged.
    """
    return " ".join(reversed(s.split()))
