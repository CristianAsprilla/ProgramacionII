import unittest
from main import extension


class TestExtension(unittest.TestCase):

    def test_extension_simple(self):
        self.assertEqual("pdf", extension("documento.pdf"))

    def test_extension_python(self):
        self.assertEqual("py", extension("script.py"))

    def test_extension_csv(self):
        self.assertEqual("csv", extension("datos.csv"))

    def test_sin_extension_retorna_vacio(self):
        self.assertEqual("", extension("README"))

    def test_extension_con_mayusculas(self):
        # Case-sensitive: preservamos las mayusculas
        self.assertEqual("PNG", extension("foto.PNG"))

    def test_archivo_con_punto_al_final_no_tiene_extension(self):
        # 'archivo.' no tiene extension
        self.assertEqual("", extension("archivo."))

    def test_multiples_puntos_usa_el_ultimo(self):
        # 'datos.backup.tar.gz' -> 'gz'
        self.assertEqual("gz", extension("datos.backup.tar.gz"))