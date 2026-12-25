"""Comprueba un entorno de estudiante con dos ejemplos reales del curso."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


CURSO = Path(__file__).resolve().parent.parent


class InstalacionDelCurso(unittest.TestCase):
    def test_interprete_del_curso(self):
        rama = (CURSO / ".python-version").read_text(encoding="utf-8").strip()
        actual = f"{sys.version_info.major}.{sys.version_info.minor}"
        self.assertEqual(actual, rama, "Usa uv run o selecciona la .venv del curso en PyCharm.")
        self.assertNotEqual(sys.prefix, sys.base_prefix, "Ejecuta con el entorno virtual del curso.")

    def test_carpeta_del_estudiante_es_editable(self):
        with tempfile.TemporaryDirectory(dir=CURSO) as carpeta:
            prueba = Path(carpeta) / "prueba.txt"
            prueba.write_text("prueba", encoding="utf-8")
            self.assertEqual(prueba.read_text(encoding="utf-8"), "prueba")

    def test_ejecucion_de_ejemplos(self):
        casos = {
            "lesson_02_ambiente_desarrollo/theory_task/main.py": ["Hola, mundo!"],
            "lesson_07_control_repetitivo/theory_task/main.py": ["1", "2", "3", "4", "5"],
        }
        for archivo, salida in casos.items():
            with self.subTest(archivo=archivo):
                programa = subprocess.run(
                    [sys.executable, str(CURSO / archivo)], capture_output=True, text=True, timeout=10,
                )
                self.assertEqual(programa.returncode, 0, programa.stderr)
                self.assertEqual(programa.stdout.splitlines(), salida)


if __name__ == "__main__":
    print(f"Python {sys.version.split()[0]} en {sys.executable}", flush=True)
    unittest.main(verbosity=2)
