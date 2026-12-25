import unittest

from main import buscar_tiempo, ordenar_tiempos


class PruebasVector(unittest.TestCase):
    def test_busqueda_retorna_la_primera_coincidencia(self):
        self.assertEqual(0, buscar_tiempo([18, 15, 18, 16], 18))
        self.assertEqual(3, buscar_tiempo([18, 15, 18, 16], 16))

    def test_busqueda_sin_coincidencias(self):
        self.assertEqual(-1, buscar_tiempo([18, 15], 20))
        self.assertEqual(-1, buscar_tiempo([], 20))

    def test_ordenamiento_conserva_los_datos_originales(self):
        tiempos = [18, 15, 18, 16]
        self.assertEqual([15, 16, 18, 18], ordenar_tiempos(tiempos))
        self.assertEqual([18, 15, 18, 16], tiempos)
        self.assertEqual([], ordenar_tiempos([]))
