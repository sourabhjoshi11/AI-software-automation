
# tests.py
import unittest
from calculator import Calculator

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calc = Calculator()

    def test_multiply(self):
        self.assertEqual(self.calc.multiply(2, 3), 6)
        self.assertEqual(self.calc.multiply(-2, 3), -6)
        self.assertEqual(self.calc.multiply(0, 3), 0)

    def test_divide(self):
        self.assertEqual(self.calc.divide(6, 3), 2)
        self.assertEqual(self.calc.divide(-6, 3), -2)
        self.assertRaises(ZeroDivisionError, self.calc.divide, 6, 0)

    def test_multiply_with_float(self):
        self.assertAlmostEqual(self.calc.multiply(2.5, 3), 7.5)
        self.assertAlmostEqual(self.calc.multiply(-2.5, 3), -7.5)

    def test_divide_with_float(self):
        self.assertAlmostEqual(self.calc.divide(6.5, 3), 2.1666666666666665)
        self.assertAlmostEqual(self.calc.divide(-6.5, 3), -2.1666666666666665)

if __name__ == '__main__':
    unittest.main()