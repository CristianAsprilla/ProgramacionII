import unittest
from main import calcular_imc, clasificar_imc


class TestCalcularIMC(unittest.TestCase):

    def test_imc_normal(self):
        # 70 / 1.75^2 = 22.857... -> 22.86
        self.assertAlmostEqual(22.86, calcular_imc(70, 1.75), places=2)

    def test_imc_bajo_peso(self):
        # 50 / 1.75^2 = 16.326... -> 16.33
        self.assertAlmostEqual(16.33, calcular_imc(50, 1.75), places=2)

    def test_imc_sobrepeso(self):
        # 85 / 1.70^2 = 29.41
        self.assertAlmostEqual(29.41, calcular_imc(85, 1.70), places=2)

    def test_imc_obesidad(self):
        # 120 / 1.70^2 = 41.52
        self.assertAlmostEqual(41.52, calcular_imc(120, 1.70), places=2)


class TestClasificarIMC(unittest.TestCase):

    def test_bajo_peso(self):
        self.assertEqual("Bajo peso", clasificar_imc(17.0))
        self.assertEqual("Bajo peso", clasificar_imc(18.4))

    def test_normal(self):
        self.assertEqual("Normal", clasificar_imc(18.5))
        self.assertEqual("Normal", clasificar_imc(22.5))
        self.assertEqual("Normal", clasificar_imc(24.9))

    def test_sobrepeso(self):
        self.assertEqual("Sobrepeso", clasificar_imc(25.0))
        self.assertEqual("Sobrepeso", clasificar_imc(29.9))

    def test_obesidad(self):
        self.assertEqual("Obesidad", clasificar_imc(30.0))
        self.assertEqual("Obesidad", clasificar_imc(45.0))
