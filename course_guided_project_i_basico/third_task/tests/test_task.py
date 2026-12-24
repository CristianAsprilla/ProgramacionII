import unittest
from unittest.mock import patch

from main import leer_edad, leer_nombre


class TestLeerEntrada(unittest.TestCase):
    def test_leer_nombre_quita_espacios_en_los_extremos(self):
        with patch("builtins.input", return_value="  Ana María  ") as leer:
            self.assertEqual(leer_nombre(), "Ana María")
        leer.assert_called_once()

    def test_leer_edad_devuelve_un_entero(self):
        with patch("builtins.input", return_value="17") as leer:
            edad = leer_edad()
        self.assertEqual(edad, 17)
        self.assertIsInstance(edad, int)
        leer.assert_called_once()
