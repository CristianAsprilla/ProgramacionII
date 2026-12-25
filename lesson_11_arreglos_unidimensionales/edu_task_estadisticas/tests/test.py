import unittest
from main import estadisticas
class Pruebas(unittest.TestCase):
    def test_vacia(self): self.assertEqual({"minima":0,"maxima":0,"suma":0,"promedio":0}, estadisticas([]))
    def test_uno(self): self.assertEqual({"minima":4,"maxima":4,"suma":4,"promedio":4}, estadisticas([4]))
    def test_varias(self): self.assertEqual({"minima":3,"maxima":5,"suma":12,"promedio":4}, estadisticas([3,5,4]))
