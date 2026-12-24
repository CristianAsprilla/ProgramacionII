import unittest
from main import calcular_imc, categoria_imc


class TestIMC(unittest.TestCase):

    def test_imc_normal(self):
        self.assertAlmostEqual(22.86, calcular_imc(70, 1.75), places=2)

    def test_imc_bajo(self):
        self.assertAlmostEqual(17.30, calcular_imc(50, 1.70), places=2)

    def test_categoria_bajo(self):
        self.assertEqual("bajo peso", categoria_imc(17.0))

    def test_categoria_normal(self):
        self.assertEqual("normal", categoria_imc(22.0))

    def test_categoria_sobrepeso(self):
        self.assertEqual("sobrepeso", categoria_imc(27.0))

    def test_categoria_obesidad(self):
        self.assertEqual("obesidad", categoria_imc(33.0))
