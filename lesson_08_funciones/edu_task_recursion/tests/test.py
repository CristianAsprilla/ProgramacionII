import unittest
from main import fibonacci_recursivo


class TestFibonacciRecursivo(unittest.TestCase):
    def test_casos_base(self):
        self.assertEqual(0, fibonacci_recursivo(0))
        self.assertEqual(1, fibonacci_recursivo(1))

    def test_valores_intermedios(self):
        self.assertEqual(1, fibonacci_recursivo(2))
        self.assertEqual(2, fibonacci_recursivo(3))
        self.assertEqual(5, fibonacci_recursivo(5))
        self.assertEqual(55, fibonacci_recursivo(10))

    def test_negativo(self):
        with self.assertRaises(ValueError):
            fibonacci_recursivo(-1)


if __name__ == "__main__":
    unittest.main()