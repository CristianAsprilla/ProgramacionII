import unittest
from main import contar_comentarios


class TestContarComentarios(unittest.TestCase):

    def test_codigo_sin_comentarios(self):
        codigo = "x = 5\ny = 10\nprint(x)"
        self.assertEqual(0, contar_comentarios(codigo))

    def test_una_linea_de_comentario(self):
        codigo = "# hola mundo\nx = 5"
        self.assertEqual(1, contar_comentarios(codigo))

    def test_multiples_comentarios(self):
        codigo = "# primero\nx = 5\n# segundo\ny = 10\n# tercero"
        self.assertEqual(3, contar_comentarios(codigo))

    def test_codigo_vacio(self):
        self.assertEqual(0, contar_comentarios(""))

    def test_solo_comentarios(self):
        codigo = "# solo comentarios\n# mas comentarios"
        self.assertEqual(2, contar_comentarios(codigo))