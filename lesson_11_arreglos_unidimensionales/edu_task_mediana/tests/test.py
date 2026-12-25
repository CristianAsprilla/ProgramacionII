import unittest
from main import mediana


class PruebasMediana(unittest.TestCase):
    def test_lista_vacia(self):
        self.assertIsNone(mediana([]))

    def test_un_elemento(self):
        self.assertEqual(4.8, mediana([4.8]))

    def test_dos_elementos(self):
        self.assertAlmostEqual(4.0, mediana([3.0, 5.0]))

    def test_cantidad_impar(self):
        self.assertAlmostEqual(4.5, mediana([4.0, 4.5, 5.0]))

    def test_cantidad_par(self):
        self.assertAlmostEqual(4.25, mediana([3.0, 4.0, 4.5, 5.0]))

    def test_no_ordenadas(self):
        self.assertAlmostEqual(4.25, mediana([5.0, 3.0, 4.0, 4.5]))