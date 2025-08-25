from unittest import TestCase

from main import factorial


class TestFactorial(TestCase):
    def test_positive(self):
        self.assertEqual(factorial(7), 5040)

    def test_negative_number(self):
        self.assertRaises(ValueError, factorial, -5)

    def test_non_integer_number(self):
        self.assertRaises(ValueError, factorial, 4.5)

    def test_zero(self):
        self.assertEqual(factorial(0), 1)

    def test_one(self):
        self.assertEqual(factorial(1), 1)