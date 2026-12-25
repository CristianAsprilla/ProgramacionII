import unittest
from main import factorial_modular


class TestFactorialModular(unittest.TestCase):

    def test_cero(self):
        self.assertEqual(1, factorial_modular(0))

    def test_uno(self):
        self.assertEqual(1, factorial_modular(1))

    def test_dos(self):
        self.assertEqual(2, factorial_modular(2))

    def test_tres(self):
        self.assertEqual(6, factorial_modular(3))

    def test_cinco(self):
        self.assertEqual(120, factorial_modular(5))

    def test_diez(self):
        self.assertEqual(3628800, factorial_modular(10))