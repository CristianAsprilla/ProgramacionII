import unittest
from main import clasificar_nota_colegio


class TestClasificarNotaColegio(unittest.TestCase):
    def test_excelente(self):
        self.assertEqual("Excelente", clasificar_nota_colegio(5.0))
        self.assertEqual("Excelente", clasificar_nota_colegio(4.7))
        self.assertEqual("Excelente", clasificar_nota_colegio(4.5))

    def test_muy_bueno(self):
        self.assertEqual("Muy bueno", clasificar_nota_colegio(4.4))
        self.assertEqual("Muy bueno", clasificar_nota_colegio(4.2))
        self.assertEqual("Muy bueno", clasificar_nota_colegio(4.0))

    def test_bueno(self):
        self.assertEqual("Bueno", clasificar_nota_colegio(3.9))
        self.assertEqual("Bueno", clasificar_nota_colegio(3.7))
        self.assertEqual("Bueno", clasificar_nota_colegio(3.5))

    def test_minimo_aprobatorio(self):
        self.assertEqual("Mínimo aprobatorio", clasificar_nota_colegio(3.4))
        self.assertEqual("Mínimo aprobatorio", clasificar_nota_colegio(3.2))
        self.assertEqual("Mínimo aprobatorio", clasificar_nota_colegio(3.0))

    def test_reprobado(self):
        self.assertEqual("Reprobado", clasificar_nota_colegio(2.9))
        self.assertEqual("Reprobado", clasificar_nota_colegio(1.0))

    def test_fuera_de_rango_alto(self):
        with self.assertRaises(ValueError):
            clasificar_nota_colegio(5.1)

    def test_fuera_de_rango_bajo(self):
        with self.assertRaises(ValueError):
            clasificar_nota_colegio(0.5)
        with self.assertRaises(ValueError):
            clasificar_nota_colegio(-1.0)


if __name__ == "__main__":
    unittest.main()
