"""Fill these in — every one of them currently returns the wrong answer."""

from collections import Counter


def count_words(text: str) -> int:
    return len(text.split())


def longest_word(text: str) -> str:
    return max(text.split(), key=len)


def char_frequency(text: str) -> dict[str, int]:
    return dict(Counter(text))
