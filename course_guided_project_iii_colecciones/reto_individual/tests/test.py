import unittest

from main import deshacer_prestamo, prestar


class PruebasPrestamos(unittest.TestCase):
    def test_registra_prestamo_por_todas_las_unidades(self):
        disponibles = {"regla": 2}
        historial = []
        self.assertTrue(prestar(disponibles, historial, "regla", 2))
        self.assertEqual({"regla": 0}, disponibles)
        self.assertEqual([("regla", 2)], historial)

    def test_rechaza_solicitudes_sin_cambiar_el_estado(self):
        for material, cantidad in [("otro", 1), ("regla", 0), ("regla", -1), ("regla", 3)]:
            with self.subTest(material=material, cantidad=cantidad):
                disponibles = {"regla": 2}
                historial = [("regla", 1)]
                self.assertFalse(prestar(disponibles, historial, material, cantidad))
                self.assertEqual({"regla": 2}, disponibles)
                self.assertEqual([("regla", 1)], historial)

    def test_deshace_en_orden_lifo(self):
        disponibles = {"regla": 1, "tijera": 1}
        historial = [("regla", 2), ("tijera", 1)]
        self.assertEqual(("tijera", 1), deshacer_prestamo(disponibles, historial))
        self.assertEqual({"regla": 1, "tijera": 2}, disponibles)
        self.assertEqual([("regla", 2)], historial)
        self.assertEqual(("regla", 2), deshacer_prestamo(disponibles, historial))
        self.assertEqual({"regla": 3, "tijera": 2}, disponibles)
        self.assertEqual([], historial)

    def test_pila_vacia(self):
        disponibles = {"regla": 1}
        self.assertIsNone(deshacer_prestamo(disponibles, []))
        self.assertEqual({"regla": 1}, disponibles)
