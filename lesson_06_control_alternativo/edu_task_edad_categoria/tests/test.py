import unittest
from main import clasificar_edad


class TestClasificarEdad(unittest.TestCase):

    def test_nino(self):
        self.assertEqual("nino", clasificar_edad(0))
        self.assertEqual("nino", clasificar_edad(5))
        self.assertEqual("nino", clasificar_edad(12))

    def test_adolescente(self):
        self.assertEqual("adolescente", clasificar_edad(13))
        self.assertEqual("adolescente", clasificar_edad(15))
        self.assertEqual("adolescente", clasificar_edad(17))

    def test_adulto(self):
        self.assertEqual("adulto", clasificar_edad(18))
        self.assertEqual("adulto", clasificar_edad(30))
        self.assertEqual("adulto", clasificar_edad(64))

    def test_adulto_mayor(self):
        self.assertEqual("adulto mayor", clasificar_edad(65))
        self.assertEqual("adulto mayor", clasificar_edad(80))

    def test_limites(self):
        # 12 es nino (inclusive)
        self.assertEqual("nino", clasificar_edad(12))
        # 13 es adolescente
        self.assertEqual("adolescente", clasificar_edad(13))
        # 64 es adulto
        self.assertEqual("adulto", clasificar_edad(64))
        # 65 es adulto mayor
        self.assertEqual("adulto mayor", clasificar_edad(65))