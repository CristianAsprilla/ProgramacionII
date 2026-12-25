import unittest
from main import (
    agregar_nota, listar_notas, calcular_promedio,
    nota_maxima, nota_minima, ejecutar_opcion
)


class TestIntegracion(unittest.TestCase):

    def test_agregar_y_listar(self):
        notas = []
        agregar_nota(notas, 80)
        agregar_nota(notas, 90)
        self.assertEqual(2, len(notas))
        self.assertIn("80", listar_notas(notas))
        self.assertIn("90", listar_notas(notas))

    def test_promedio_con_agregadas(self):
        notas = []
        agregar_nota(notas, 100)
        agregar_nota(notas, 80)
        self.assertEqual(90.0, calcular_promedio(notas))
        self.assertEqual(100, nota_maxima(notas))
        self.assertEqual(80, nota_minima(notas))


class TestEjecutarOpcion(unittest.TestCase):

    def test_opcion_salir_devuelve_false(self):
        # La opción 5 debe hacer que el programa termine.
        self.assertFalse(ejecutar_opcion("5", []))

    def test_opcion_invalida_no_termina(self):
        # Una opción inválida no debe hacer que el programa termine.
        self.assertNotEqual(ejecutar_opcion("99", []), False)
