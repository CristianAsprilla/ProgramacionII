import unittest
from main import factorial_iterativo


class TestFactorialIterativo(unittest.TestCase):
    def test_casos_base(self):
        self.assertEqual(1, factorial_iterativo(0))
        self.assertEqual(1, factorial_iterativo(1))

    def test_valores_intermedios(self):
        self.assertEqual(120, factorial_iterativo(5))
        self.assertEqual(720, factorial_iterativo(6))
        self.assertEqual(3628800, factorial_iterativo(10))

    def test_negativo(self):
        with self.assertRaises(ValueError):
            factorial_iterativo(-1)
        with self.assertRaises(ValueError):
            factorial_iterativo(-100)


if __name__ == "__main__":
    unittest.main()