import unittest

from main import calcular


class TestCalculadoraSimple(unittest.TestCase):

    def test_suma(self):
        self.assertEqual(13, calcular(8, 5, "suma"))

    def test_resta(self):
        self.assertEqual(3, calcular(8, 5, "resta"))

    def test_multiplicacion(self):
        self.assertEqual(40, calcular(8, 5, "multiplicacion"))

    def test_division(self):
        self.assertAlmostEqual(1.6, calcular(8, 5, "division"))

    def test_division_por_cero_devuelve_none(self):
        self.assertIsNone(calcular(8, 0, "division"))

    def test_operacion_desconocida_lanza_error(self):
        with self.assertRaises(ValueError):
            calcular(8, 5, "potencia")


if __name__ == "__main__":
    unittest.main()
