import unittest
from main import valor_total_catalogo, precio_promedio, cantidad_productos, resumen_catalogo


class TestEstadisticas(unittest.TestCase):

    def test_valor_total(self):
        self.assertEqual(6, valor_total_catalogo({"A": 1, "B": 2, "C": 3}))

    def test_valor_total_vacio(self):
        self.assertEqual(0, valor_total_catalogo({}))

    def test_promedio(self):
        self.assertEqual(2, precio_promedio({"A": 1, "B": 2, "C": 3}))

    def test_promedio_vacio(self):
        self.assertEqual(0, precio_promedio({}))

    def test_cantidad(self):
        self.assertEqual(2, cantidad_productos({"A": 1, "B": 2}))

    def test_cantidad_vacio(self):
        self.assertEqual(0, cantidad_productos({}))

    def test_resumen_keys(self):
        resumen = resumen_catalogo({"A": 1, "B": 2})
        for k in ["cantidad", "valor_total", "precio_promedio", "mas_caro", "mas_barato"]:
            self.assertIn(k, resumen)

    def test_resumen_valores(self):
        resumen = resumen_catalogo({"A": 1, "B": 2, "C": 3})
        self.assertEqual(3, resumen["cantidad"])
        self.assertEqual(6, resumen["valor_total"])
        self.assertEqual(2, resumen["precio_promedio"])
        self.assertEqual("C", resumen["mas_caro"])
        self.assertEqual("A", resumen["mas_barato"])
