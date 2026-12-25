import unittest
from main import sumar_elementos


class TestSumarElementos(unittest.TestCase):

    def test_lista_normal(self):
        self.assertEqual(10, sumar_elementos([1, 2, 3, 4]))

    def test_lista_vacia(self):
        self.assertEqual(0, sumar_elementos([]))

    def test_un_elemento(self):
        self.assertEqual(5, sumar_elementos([5]))

    def test_negativos(self):
        self.assertEqual(-6, sumar_elementos([-1, -2, -3]))

    def test_floats(self):
        self.assertAlmostEqual(4.0, sumar_elementos([1.5, 2.5]))