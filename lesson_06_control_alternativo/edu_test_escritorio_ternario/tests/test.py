import unittest
from main import evaluar_ternario


class TestEvaluarTernario(unittest.TestCase):

    def test_condicion_true(self):
        self.assertEqual("mayor", evaluar_ternario(True, "mayor", "menor"))

    def test_condicion_false(self):
        self.assertEqual("menor", evaluar_ternario(False, "mayor", "menor"))

    def test_con_expresion(self):
        self.assertEqual("A", evaluar_ternario(5 > 3, "A", "B"))
        self.assertEqual("B", evaluar_ternario(5 < 3, "A", "B"))

    def test_con_numeros(self):
        self.assertEqual(1, evaluar_ternario(True, 1, 0))
        self.assertEqual(0, evaluar_ternario(False, 1, 0))

    def test_con_strings(self):
        self.assertEqual("igual", evaluar_ternario(10 == 10, "igual", "diferente"))