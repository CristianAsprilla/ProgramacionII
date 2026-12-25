import unittest
from main import clasificar_desempeno, resumen_desempeno


class TestClasificar(unittest.TestCase):

    def test_excelente(self):
        self.assertEqual("Excelente", clasificar_desempeno(4.8))

    def test_muy_bueno(self):
        self.assertEqual("Muy bueno", clasificar_desempeno(4.2))

    def test_bueno(self):
        self.assertEqual("Bueno", clasificar_desempeno(3.7))

    def test_suficiente(self):
        self.assertEqual("Suficiente", clasificar_desempeno(3.2))

    def test_insuficiente(self):
        self.assertEqual("Insuficiente", clasificar_desempeno(2.5))

    def test_resumen_aprobado(self):
        resumen = resumen_desempeno([4, 4, 4])
        self.assertTrue(resumen["aprobado"])
        self.assertEqual("Muy bueno", resumen["clasificacion"])

    def test_resumen_reprobado(self):
        resumen = resumen_desempeno([2, 2, 2])
        self.assertFalse(resumen["aprobado"])
        self.assertEqual("Insuficiente", resumen["clasificacion"])

    def test_resumen_keys(self):
        resumen = resumen_desempeno([4, 5, 3])
        for k in ["promedio", "max", "min", "clasificacion", "aprobado"]:
            self.assertIn(k, resumen)
