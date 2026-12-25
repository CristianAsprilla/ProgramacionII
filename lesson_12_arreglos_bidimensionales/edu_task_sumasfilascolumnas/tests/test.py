import unittest
from main import suma_fila, suma_columna
class Pruebas(unittest.TestCase):
    m=[[1,2,3],[4,5,6],[7,8,9]]
    def test_filas(self): self.assertEqual(6,suma_fila(self.m,0)); self.assertEqual(24,suma_fila(self.m,2))
    def test_columnas(self): self.assertEqual(12,suma_columna(self.m,0)); self.assertEqual(18,suma_columna(self.m,2))
