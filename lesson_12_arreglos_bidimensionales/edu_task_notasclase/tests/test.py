import unittest
from main import promedio_estudiantes


class PruebasPromedioEstudiantes(unittest.TestCase):
    def test_matriz_de_ejemplo(self):
        matriz = [
            [4.5, 4.0, 4.8],
            [3.9, 4.2, 4.6],
            [5.0, 4.7, 4.9],
        ]
        resultado = promedio_estudiantes(matriz)
        self.assertEqual(3, len(resultado))
        self.assertAlmostEqual(4.4333, resultado[0], places=3)
        self.assertAlmostEqual(4.2333, resultado[1], places=3)
        self.assertAlmostEqual(4.8666, resultado[2], places=3)

    def test_un_solo_estudiante(self):
        self.assertAlmostEqual(4.0, promedio_estudiantes([[5.0, 4.0, 3.0]])[0])

    def test_dos_estudiantes(self):
        matriz = [
            [3.0, 3.0, 3.0],
            [5.0, 5.0, 5.0],
        ]
        resultado = promedio_estudiantes(matriz)
        self.assertEqual(2, len(resultado))
        self.assertAlmostEqual(3.0, resultado[0])
        self.assertAlmostEqual(5.0, resultado[1])