import unittest
from math import pi
from main import area_circulo, fahrenheit_a_celsius


class TestFuncionesVariadas(unittest.TestCase):
    def test_area_circulo(self):
        self.assertAlmostEqual(pi, area_circulo(1))
        self.assertAlmostEqual(4 * pi, area_circulo(2))
        self.assertAlmostEqual(0, area_circulo(0))

    def test_area_circulo_negativo(self):
        with self.assertRaises(ValueError):
            area_circulo(-1)

    def test_fahrenheit_a_celsius(self):
        self.assertAlmostEqual(0, fahrenheit_a_celsius(32))
        self.assertAlmostEqual(100, fahrenheit_a_celsius(212))
        self.assertAlmostEqual((100 - 32) * 5 / 9, fahrenheit_a_celsius(100))
        self.assertAlmostEqual(-40, fahrenheit_a_celsius(-40))


if __name__ == "__main__":
    unittest.main()