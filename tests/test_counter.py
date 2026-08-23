import unittest

from wordtools.counter import char_frequency, count_words, longest_word


class CounterTests(unittest.TestCase):
    def test_count_words_two_words_returns_two(self) -> None:
        self.assertEqual(count_words("hello world"), 2)

    def test_longest_word_picks_the_longest(self) -> None:
        self.assertEqual(longest_word("a bb ccc"), "ccc")

    def test_char_frequency_counts_every_letter(self) -> None:
        self.assertEqual(char_frequency("aab"), {"a": 2, "b": 1})
