import unittest
from main import analizar_notas


class PruebasAnalizarNotas(unittest.TestCase):
    def test_promedio_y_maxima(self):
        promedio, maxima = analizar_notas([4.0, 4.5, 5.0])
        self.assertAlmostEqual(4.5, promedio)
        self.assertEqual(5.0, maxima)

    def test_notas_decimales(self):
        promedio, maxima = analizar_notas([3.2, 4.1, 3.7, 4.0])
        self.assertAlmostEqual(3.75, promedio)
        self.assertEqual(4.1, maxima)

    def test_una_nota(self):
        promedio, maxima = analizar_notas([4.8])
        self.assertEqual(4.8, promedio)
        self.assertEqual(4.8, maxima)
