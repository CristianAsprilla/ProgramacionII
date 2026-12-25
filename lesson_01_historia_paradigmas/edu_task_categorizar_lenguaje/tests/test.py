import unittest
from main import categoria_por_ano


class TestCategoriaPorAno(unittest.TestCase):

    def test_antiguo_antes_de_1990(self):
        self.assertEqual("antiguo", categoria_por_ano(1958))
        self.assertEqual("antiguo", categoria_por_ano(1972))
        self.assertEqual("antiguo", categoria_por_ano(1989))

    def test_moderno_entre_1990_y_2010(self):
        self.assertEqual("moderno", categoria_por_ano(1990))
        self.assertEqual("moderno", categoria_por_ano(2000))
        self.assertEqual("moderno", categoria_por_ano(2010))

    def test_reciente_despues_de_2010(self):
        self.assertEqual("reciente", categoria_por_ano(2011))
        self.assertEqual("reciente", categoria_por_ano(2020))

    def test_limite_inferior_1990_es_moderno(self):
        # 1990 inclusive va a moderno
        self.assertEqual("moderno", categoria_por_ano(1990))

    def test_limite_superior_2010_es_moderno(self):
        # 2010 inclusive va a moderno, recien 2011 es reciente
        self.assertEqual("moderno", categoria_por_ano(2010))