import unittest
from main import evaluar_posfija
class Pruebas(unittest.TestCase):
    def test_suma(self): self.assertEqual(7,evaluar_posfija("3 4 +"))
    def test_dos(self): self.assertEqual(14,evaluar_posfija("3 4 + 2 *"))
    def test_tres(self): self.assertEqual(14,evaluar_posfija("5 1 2 + 4 * + 3 -"))
