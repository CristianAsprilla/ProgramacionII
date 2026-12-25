import unittest
from main import apilar_operacion, deshacer


class TestApilarOperacion(unittest.TestCase):

    def test_apilar_agregar(self):
        pila = []
        apilar_operacion(pila, {"tipo": "agregar", "nombre": "Cuaderno"})
        self.assertEqual(1, len(pila))
        self.assertEqual("Cuaderno", pila[0]["nombre"])

    def test_apilar_actualizar(self):
        pila = []
        apilar_operacion(pila, {
            "tipo": "actualizar",
            "nombre": "Lapiz",
            "delta": -5,
        })
        self.assertEqual(-5, pila[0]["delta"])


class TestDeshacer(unittest.TestCase):

    def test_deshacer_agregar_elimina_producto(self):
        catalogo = {"Cuaderno": {"precio": 2.5, "stock": 20}}
        pila = [{"tipo": "agregar", "nombre": "Cuaderno"}]
        resultado = deshacer(catalogo, pila)
        self.assertIsNotNone(resultado, msg="Debe devolver un mensaje")
        self.assertNotIn("Cuaderno", catalogo, msg="El producto debe haberse eliminado")
        self.assertEqual(0, len(pila), msg="La pila debe quedar vacía")

    def test_deshacer_actualizar_revierte_stock(self):
        catalogo = {"Lapiz": {"precio": 0.5, "stock": 100}}
        pila = [{"tipo": "actualizar", "nombre": "Lapiz", "delta": -10}]
        deshacer(catalogo, pila)
        self.assertEqual(110, catalogo["Lapiz"]["stock"], msg="El stock debe volver a 110")

    def test_deshacer_pila_vacia(self):
        catalogo = {}
        pila = []
        resultado = deshacer(catalogo, pila)
        self.assertIsNone(resultado, msg="Pila vacía debe devolver None")

    def test_deshacer_multiple(self):
        catalogo = {"A": {"precio": 1.0, "stock": 7}}
        pila = [
            {"tipo": "agregar", "nombre": "A"},
            {"tipo": "actualizar", "nombre": "A", "delta": 2},
        ]
        deshacer(catalogo, pila)
        self.assertEqual(5, catalogo["A"]["stock"])
        deshacer(catalogo, pila)
        self.assertNotIn("A", catalogo)
        self.assertEqual([], pila)
