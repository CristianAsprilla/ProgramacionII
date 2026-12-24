import unittest

from main import agregar_en_sitio, crear_lista_ampliada


class PruebasParametros(unittest.TestCase):
    def test_procedimiento_modifica_el_objeto_compartido(self):
        asistencia = ["Ana"]
        alias = asistencia
        self.assertIsNone(agregar_en_sitio(asistencia, "Luis"))
        self.assertEqual(alias, ["Ana", "Luis"])

    def test_funcion_devuelve_otra_lista(self):
        asistencia = ["Ana"]
        resultado = crear_lista_ampliada(asistencia, "Luis")
        self.assertEqual(resultado, ["Ana", "Luis"])
        self.assertEqual(asistencia, ["Ana"])
        self.assertIsNot(resultado, asistencia)
