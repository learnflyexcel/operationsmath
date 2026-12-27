import math
import sys
import unittest
from pathlib import Path

# src/ is not an installed package, so make it importable.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from operations import add


class TestAdd(unittest.TestCase):
    def test_integers(self):
        self.assertEqual(add(2, 3), 5)

    def test_negative_numbers(self):
        self.assertEqual(add(-2, -3), -5)

    def test_mixed_signs(self):
        self.assertEqual(add(-2, 3), 1)

    def test_opposites_cancel_out(self):
        self.assertEqual(add(7, -7), 0)

    def test_adding_zero_changes_nothing(self):
        for n in (0, 5, -5, 2.5):
            with self.subTest(n=n):
                self.assertEqual(add(n, 0), n)
                self.assertEqual(add(0, n), n)

    def test_order_does_not_matter(self):
        for a, b in ((2, 3), (-4, 9), (1.5, -2)):
            with self.subTest(a=a, b=b):
                self.assertEqual(add(a, b), add(b, a))

    def test_decimals(self):
        # 0.1 + 0.2 is not exactly 0.3 in floating point.
        self.assertAlmostEqual(add(0.1, 0.2), 0.3)

    def test_integer_plus_decimal(self):
        self.assertEqual(add(1, 2.5), 3.5)

    def test_large_integers_are_exact(self):
        self.assertEqual(add(10**30, 1), 10**30 + 1)

    def test_infinity(self):
        self.assertEqual(add(math.inf, 1), math.inf)

    def test_number_plus_string_raises_type_error(self):
        with self.assertRaises(TypeError):
            add(1, "2")

    def test_missing_argument_raises_type_error(self):
        with self.assertRaises(TypeError):
            add(1)


if __name__ == "__main__":
    unittest.main()
