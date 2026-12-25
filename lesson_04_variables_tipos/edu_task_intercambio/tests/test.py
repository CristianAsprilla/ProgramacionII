import unittest

from main import intercambiar


class TestIntercambiar(unittest.TestCase):

    def test_intercambia_numeros_positivos(self):
        self.assertEqual((8, 3), intercambiar(3, 8))

    def test_intercambia_un_numero_negativo(self):
        self.assertEqual((7, -4), intercambiar(-4, 7))

    def test_intercambia_dos_numeros_negativos(self):
        self.assertEqual((-9, -2), intercambiar(-2, -9))

    def test_intercambia_textos_y_devuelve_una_tupla(self):
        resultado = intercambiar("Colón", "Panamá")
        self.assertIsInstance(resultado, tuple)
        self.assertEqual(("Panamá", "Colón"), resultado)


if __name__ == "__main__":
    unittest.main()
