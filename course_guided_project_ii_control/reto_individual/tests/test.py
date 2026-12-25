import unittest

from main import resumir_asistencia


class PruebasAsistencia(unittest.TestCase):
    def test_total_y_minimo_inclusivo(self):
        asistencias = [8, 10, 12]
        self.assertEqual((30, 2), resumir_asistencia(asistencias, 10))
        self.assertEqual([8, 10, 12], asistencias)

    def test_lista_vacia(self):
        self.assertEqual((0, 0), resumir_asistencia([], 10))

    def test_ningun_dia_alcanza_el_minimo(self):
        self.assertEqual((9, 0), resumir_asistencia([4, 2, 3], 5))

    def test_minimo_cero_incluye_dias_sin_asistencia(self):
        self.assertEqual((0, 1), resumir_asistencia([0], 0))
