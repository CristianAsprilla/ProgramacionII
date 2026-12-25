import unittest
from main import tipo_variable


class TestTipoVariable(unittest.TestCase):

    def test_int(self):
        self.assertEqual("int", tipo_variable(5))
        self.assertEqual("int", tipo_variable(0))
        self.assertEqual("int", tipo_variable(-10))

    def test_float(self):
        self.assertEqual("float", tipo_variable(3.14))
        self.assertEqual("float", tipo_variable(0.0))
        self.assertEqual("float", tipo_variable(-2.5))

    def test_str(self):
        self.assertEqual("str", tipo_variable("hola"))
        self.assertEqual("str", tipo_variable(""))

    def test_bool(self):
        self.assertEqual("bool", tipo_variable(True))
        self.assertEqual("bool", tipo_variable(False))

    def test_list(self):
        self.assertEqual("list", tipo_variable([1, 2]))
        self.assertEqual("list", tipo_variable([]))

    def test_otros(self):
        self.assertEqual("otro", tipo_variable((1, 2)))
        self.assertEqual("otro", tipo_variable({1: 2}))
        self.assertEqual("otro", tipo_variable(None))