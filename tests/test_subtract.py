import math
import sys
import unittest
from pathlib import Path

# src/ is not an installed package, so make it importable.
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from operations import add, subtract


class TestSubtract(unittest.TestCase):
    def test_integers(self):
        self.assertEqual(subtract(5, 3), 2)

    def test_result_can_be_negative(self):
        self.assertEqual(subtract(3, 5), -2)

    def test_negative_numbers(self):
        self.assertEqual(subtract(-2, -3), 1)

    def test_mixed_signs(self):
        self.assertEqual(subtract(-2, 3), -5)
        self.assertEqual(subtract(2, -3), 5)

    def test_number_minus_itself_is_zero(self):
        for n in (0, 7, -7, 2.5):
            with self.subTest(n=n):
                self.assertEqual(subtract(n, n), 0)

    def test_subtracting_zero_changes_nothing(self):
        for n in (0, 5, -5, 2.5):
            with self.subTest(n=n):
                self.assertEqual(subtract(n, 0), n)

    def test_subtracting_from_zero_negates(self):
        for n in (0, 5, -5, 2.5):
            with self.subTest(n=n):
                self.assertEqual(subtract(0, n), -n)

    def test_swapping_order_negates_result(self):
        for a, b in ((2, 3), (-4, 9), (1.5, -2)):
            with self.subTest(a=a, b=b):
                self.assertEqual(subtract(a, b), -subtract(b, a))

    def test_undoes_add(self):
        for a, b in ((2, 3), (-4, 9), (1.5, -2)):
            with self.subTest(a=a, b=b):
                self.assertEqual(subtract(add(a, b), b), a)

    def test_decimals(self):
        # 0.3 - 0.1 is not exactly 0.2 in floating point.
        self.assertAlmostEqual(subtract(0.3, 0.1), 0.2)

    def test_integer_minus_decimal(self):
        self.assertEqual(subtract(4, 2.5), 1.5)

    def test_large_integers_are_exact(self):
        self.assertEqual(subtract(10**30, 1), 10**30 - 1)

    def test_infinity(self):
        self.assertEqual(subtract(math.inf, 1), math.inf)
        self.assertEqual(subtract(1, math.inf), -math.inf)

    def test_infinity_minus_infinity_is_nan(self):
        self.assertTrue(math.isnan(subtract(math.inf, math.inf)))

    def test_number_minus_string_raises_type_error(self):
        with self.assertRaises(TypeError):
            subtract(1, "2")

    def test_missing_argument_raises_type_error(self):
        with self.assertRaises(TypeError):
            subtract(1)


if __name__ == "__main__":
    unittest.main()
