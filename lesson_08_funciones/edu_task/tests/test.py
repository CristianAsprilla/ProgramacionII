import unittest
from main import factorial
class TestFactorial(unittest.TestCase):
    def test_valores(self):
        self.assertEqual(1, factorial(0))
        self.assertEqual(1, factorial(1))
        self.assertEqual(120, factorial(5))
        self.assertEqual(40320, factorial(8))
    def test_negativo(self):
        with self.assertRaises(ValueError): factorial(-2)
if __name__ == "__main__": unittest.main()
