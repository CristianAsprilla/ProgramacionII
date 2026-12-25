from contextlib import redirect_stdout
from io import StringIO
import re
import unittest
from unittest.mock import patch

from main import main


class TestMain(unittest.TestCase):
    def test_muestra_la_tarjeta_con_los_datos_de_entrada(self):
        salida = StringIO()
        with patch("builtins.input", side_effect=["Maria", "17", "70", "1.75"]):
            with redirect_stdout(salida):
                main()

        texto = salida.getvalue()
        for etiqueta, valor in (
            ("Nombre", "Maria"),
            ("Edad", "17"),
            ("Peso", "70"),
            ("Altura", "1.75"),
            ("IMC", "22.86"),
        ):
            with self.subTest(etiqueta=etiqueta):
                self.assertRegex(texto, rf"(?m)^{etiqueta}:\s*{re.escape(valor)}")
