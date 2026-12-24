import unittest

from main import resumir_asistencia


class PruebasAsistencia(unittest.TestCase):
    def test_total_y_minimo_inclusivo(self):
        asistencias = [8, 10, 12]
        self.assertEqual(resumir_asistencia(asistencias, 10), (30, 2))
        self.assertEqual(asistencias, [8, 10, 12])

    def test_lista_vacia(self):
        self.assertEqual(resumir_asistencia([], 10), (0, 0))

    def test_ningun_dia_alcanza_el_minimo(self):
        self.assertEqual(resumir_asistencia([4, 2, 3], 5), (9, 0))

    def test_minimo_cero_incluye_dias_sin_asistencia(self):
        self.assertEqual(resumir_asistencia([0], 0), (0, 1))
