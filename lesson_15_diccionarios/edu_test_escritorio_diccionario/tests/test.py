import unittest
from main import simular_diccionario


class TestSimularDiccionario(unittest.TestCase):

    def test_solo_set(self):
        ops = ["set a 1", "set b 2"]
        self.assertEqual([], simular_diccionario(ops))

    def test_solo_get_existente(self):
        ops = ["get a"]
        # sin set previo, retorna None
        self.assertEqual([None], simular_diccionario(ops))

    def test_set_y_get(self):
        ops = ["set nombre Ana", "get nombre"]
        self.assertEqual(["Ana"], simular_diccionario(ops))

    def test_mezcla(self):
        ops = ["set nombre Ana", "set edad 17", "get nombre", "get ciudad"]
        # ciudad no existe, retorna None
        self.assertEqual(["Ana", None], simular_diccionario(ops))

    def test_conserva_valores_numericos_como_texto(self):
        ops = ["set x 010", "get x"]
        self.assertEqual(["010"], simular_diccionario(ops))

    def test_sobreescribir(self):
        ops = ["set x 1", "set x 2", "get x"]
        self.assertEqual(["2"], simular_diccionario(ops))
