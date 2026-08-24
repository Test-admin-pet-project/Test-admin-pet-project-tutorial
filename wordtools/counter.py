"""Fill these in — every one of them currently returns the wrong answer."""


def count_words(text: str) -> int:
    return len(text.split())


def longest_word(text: str) -> str:
    words = text.split()
    return max(words, key=len) if words else ""


def char_frequency(text: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1
    return counts
