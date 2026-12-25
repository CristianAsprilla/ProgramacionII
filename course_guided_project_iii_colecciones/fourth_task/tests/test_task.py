import unittest
from contextlib import redirect_stdout
from io import StringIO

from main import (
    registrar_venta, generar_reporte, ejecutar_opcion,
)


class TestRegistrarVenta(unittest.TestCase):

    def test_registrar_venta_trim1(self):
        ventas = [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]]
        registrar_venta(ventas, 0, 0, 5)
        self.assertEqual(5, ventas[0][0])
        # El total (fila 3) también debe haberse incrementado
        self.assertEqual(5, ventas[3][0])

    def test_registrar_venta_trim2(self):
        ventas = [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]]
        registrar_venta(ventas, 1, 1, 10)
        self.assertEqual(10, ventas[1][1])
        self.assertEqual(10, ventas[3][1])

    def test_registrar_venta_acumula(self):
        ventas = [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, 0]]
        registrar_venta(ventas, 0, 0, 3)
        registrar_venta(ventas, 0, 0, 7)
        self.assertEqual(10, ventas[0][0])
        self.assertEqual(10, ventas[3][0])


class TestGenerarReporte(unittest.TestCase):

    def test_reporte_no_vacio_con_datos(self):
        ventas = [[5, 0, 0], [3, 0, 0], [2, 0, 0], [10, 0, 0]]
        catalogo = {"Cuaderno": {"precio": 2.5, "stock": 20}}
        reporte = generar_reporte(ventas, catalogo)
        self.assertIsInstance(reporte, str)
        self.assertTrue(len(reporte) > 0)
        self.assertIn("10", reporte, msg="El reporte debe mostrar el total 10")


class TestEjecutarOpcion(unittest.TestCase):

    def test_opcion_deshacer_revierte_ultima_operacion(self):
        catalogo = {"Cuaderno": {"precio": 2.5, "stock": 20}}
        pila = [{"tipo": "agregar", "nombre": "Cuaderno"}]
        ventas = [[0, 0, 0] for _ in range(4)]
        with redirect_stdout(StringIO()):
            continuar = ejecutar_opcion("4", catalogo, ventas, [], pila)
        self.assertIs(continuar, True)
        self.assertEqual({}, catalogo)
        self.assertEqual([], pila)

    def test_opcion_salir_devuelve_false(self):
        ventas = [[0, 0, 0] for _ in range(4)]
        self.assertIs(ejecutar_opcion("6", {}, ventas, [], []), False)

    def test_opcion_invalida_no_termina(self):
        ventas = [[0, 0, 0] for _ in range(4)]
        self.assertIs(ejecutar_opcion("99", {}, ventas, [], []), True)
