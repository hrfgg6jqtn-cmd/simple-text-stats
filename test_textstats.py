import unittest

from textstats import analyze


class AnalyzeTests(unittest.TestCase):
    def test_empty_text(self):
        self.assertEqual(
            analyze(""),
            {"lines": 0, "words": 0, "characters": 0, "sentences": 0},
        )

    def test_mixed_text(self):
        stats = analyze("Hello world! This is tiny.\nSecond line.")
        self.assertEqual(stats["words"], 7)
        self.assertEqual(stats["sentences"], 3)
        self.assertEqual(stats["lines"], 2)
        self.assertEqual(stats["characters"], 39)


if __name__ == "__main__":
    unittest.main()
