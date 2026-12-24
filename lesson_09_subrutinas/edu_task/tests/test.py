import unittest
from math import pi
from geometria import area_circulo, area_rectangulo
from main import resumen_areas
class TestGeometria(unittest.TestCase):
    def test_areas(self):
        self.assertAlmostEqual(4 * pi, area_circulo(2))
        self.assertEqual(20, area_rectangulo(5, 4))
        self.assertEqual((pi, 6), resumen_areas(1, 2, 3))
    def test_negativos(self):
        with self.assertRaises(ValueError): area_circulo(-1)
        with self.assertRaises(ValueError): area_rectangulo(2, -1)
if __name__ == "__main__": unittest.main()
