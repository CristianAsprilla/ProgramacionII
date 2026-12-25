import unittest
from main import ordenar_por_precio, producto_mas_caro, producto_mas_barato


class TestOrdenar(unittest.TestCase):

    def test_ordenar_ascendente(self):
        resultado = ordenar_por_precio({"A": 3, "B": 1, "C": 2})
        self.assertEqual([("B", 1), ("C", 2), ("A", 3)], resultado)

    def test_ordenar_descendente(self):
        resultado = ordenar_por_precio({"A": 3, "B": 1, "C": 2}, descendente=True)
        self.assertEqual([("A", 3), ("C", 2), ("B", 1)], resultado)

    def test_mas_caro(self):
        catalogo = {"A": 1, "B": 5, "C": 3}
        self.assertEqual("B", producto_mas_caro(catalogo))

    def test_mas_caro_vacio(self):
        self.assertIsNone(producto_mas_caro({}))

    def test_mas_barato(self):
        catalogo = {"A": 1, "B": 5, "C": 3}
        self.assertEqual("A", producto_mas_barato(catalogo))

    def test_mas_barato_vacio(self):
        self.assertIsNone(producto_mas_barato({}))
