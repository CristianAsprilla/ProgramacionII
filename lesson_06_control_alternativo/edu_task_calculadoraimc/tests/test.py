import unittest
from main import evaluar_imc


class TestIMC(unittest.TestCase):
    def test_bajo_peso(self):
        # IMC = 50 / (1.70^2) ≈ 17.30 -> Bajo peso
        self.assertEqual("Bajo peso", evaluar_imc(50, 1.70))

    def test_normal(self):
        # IMC = 70 / (1.75^2) ≈ 22.86 -> Normal
        self.assertEqual("Normal", evaluar_imc(70, 1.75))
        # Límite inferior de Normal
        self.assertEqual("Normal", evaluar_imc(74, 2.0))

    def test_sobrepeso(self):
        # IMC = 80 / (1.70^2) ≈ 27.68 -> Sobrepeso
        self.assertEqual("Sobrepeso", evaluar_imc(80, 1.70))
        # Límite inferior de Sobrepeso
        self.assertEqual("Sobrepeso", evaluar_imc(100, 2.0))

    def test_obesidad(self):
        # IMC = 100 / (1.70^2) ≈ 34.60 -> Obesidad
        self.assertEqual("Obesidad", evaluar_imc(100, 1.70))
        # Límite inferior de Obesidad
        self.assertEqual("Obesidad", evaluar_imc(120, 2.0))

    def test_altura_invalida(self):
        with self.assertRaises(ValueError):
            evaluar_imc(70, 0)
        with self.assertRaises(ValueError):
            evaluar_imc(70, -1.5)

    def test_peso_invalido(self):
        with self.assertRaises(ValueError):
            evaluar_imc(-5, 1.70)


if __name__ == "__main__":
    unittest.main()
