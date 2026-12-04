
import unittest

from src.main import calculate_priority


class TestCalculatePriority(unittest.TestCase):

    def test_low_priority(self):
        score, priority = calculate_priority(1, 1)

        self.assertEqual(score, 1)
        self.assertEqual(priority, "Низкий")

    def test_medium_priority(self):
        score, priority = calculate_priority(2, 2)

        self.assertEqual(score, 4)
        self.assertEqual(priority, "Средний")

    def test_high_priority(self):
        score, priority = calculate_priority(3, 3)

        self.assertEqual(score, 10)
        self.assertEqual(priority, "Высокий")

    def test_invalid_severity(self):
        with self.assertRaises(ValueError):
            calculate_priority(5, 2)

    def test_invalid_reproducibility(self):
        with self.assertRaises(ValueError):
            calculate_priority(2, 0)

    def test_non_integer_input(self):
        with self.assertRaises(ValueError):
            calculate_priority("abc", 2)


if __name__ == "__main__":
    unittest.main()
