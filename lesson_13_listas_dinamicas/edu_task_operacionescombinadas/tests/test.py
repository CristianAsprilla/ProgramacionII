import unittest
from main import filtrar_mayores, duplicar
class Pruebas(unittest.TestCase):
    def test_filtrar(self): self.assertEqual([4,6],filtrar_mayores([1,4,6,2],3))
    def test_duplicar(self): self.assertEqual([1,1,2,2],duplicar([1,2]))
