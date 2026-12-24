import unittest

from main import buscar_tiempo, ordenar_tiempos


class PruebasVector(unittest.TestCase):
    def test_busqueda_retorna_la_primera_coincidencia(self):
        self.assertEqual(buscar_tiempo([18, 15, 18, 16], 18), 0)
        self.assertEqual(buscar_tiempo([18, 15, 18, 16], 16), 3)

    def test_busqueda_sin_coincidencias(self):
        self.assertEqual(buscar_tiempo([18, 15], 20), -1)
        self.assertEqual(buscar_tiempo([], 20), -1)

    def test_ordenamiento_conserva_los_datos_originales(self):
        tiempos = [18, 15, 18, 16]
        self.assertEqual(ordenar_tiempos(tiempos), [15, 16, 18, 18])
        self.assertEqual(tiempos, [18, 15, 18, 16])
        self.assertEqual(ordenar_tiempos([]), [])
