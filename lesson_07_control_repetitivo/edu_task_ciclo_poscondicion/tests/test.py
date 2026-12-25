import unittest
from unittest.mock import patch

from main import sumar_ventas


class PruebasSumarVentas(unittest.TestCase):
    def test_lee_al_menos_una_vez(self):
        with patch("builtins.input", side_effect=["0"]) as leer:
            self.assertEqual(0, sumar_ventas())
        leer.assert_called_once()

    def test_acumula_hasta_el_primer_cero(self):
        with patch("builtins.input", side_effect=["12", "8", "0", "99"]) as leer:
            self.assertEqual(20, sumar_ventas())
        self.assertEqual(3, leer.call_count)
