"""Crea el paquete docente público y el paquete reservado con claves y soluciones."""

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


CURSO = Path(__file__).resolve().parent.parent
PDF = "outputs/programacionii-presentaciones"
EVALUACION = "outputs/programacionii-evaluacion"

# La lista es explícita para que un archivo nuevo no se publique por accidente.
PUBLICO = (
    "README.md", "Plan Anual*.docx", "INICIO.md", "LICENSE", "COLABORADORES.md", ".python-version", ".noai", "pyproject.toml",
    "uv.lock", "course-info.yaml", "docs/COBERTURA_MEDUCA.md", "docs/EVALUACION_DOCENTE.md",
    "docs/INSTALACION_LABORATORIO.md", "docs/presentaciones/*.md", "docs/presentaciones/*.tex",
    "docs/presentaciones/*.svg", "docs/presentaciones/ejemplos/*.py",
    "herramientas/comprobar_instalacion.py", "herramientas/calificar_lote.py",
    f"{PDF}/01-historia-y-paradigmas.pdf", f"{PDF}/trimestre-*.pdf",
    f"{EVALUACION}/Rubricas_Programacion_II_publica.xlsx",
    "lesson_[0-9][0-9]_*/**/*", "course_guided_project_*/**/*",
)
RESERVADO = (
    "docs/soluciones_autor/README.md", "docs/soluciones_autor/*.patch",
    "herramientas/verificar_curso.py", f"{EVALUACION}/Evaluacion_Programacion_II.xlsx",
)


def reunir(patrones):
    """Devuelve las rutas relativas y falla si un patrón no encuentra archivos."""
    rutas = set()
    for patron in patrones:
        encontrados = {
            ruta.relative_to(CURSO) for ruta in CURSO.glob(patron)
            if ruta.is_file() and "__pycache__" not in ruta.parts and not ruta.name.endswith("-remote-info.yaml")
        }
        if not encontrados:
            raise FileNotFoundError(f"Falta {patron}.")
        rutas |= encontrados
    return sorted(rutas)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", help="Identificador de la entrega, por ejemplo 2026-12-24.")
    parser.add_argument("--salida", type=Path, default=CURSO / "outputs/publicacion")
    opciones = parser.parse_args()
    paquetes = {"Docente-Publico": PUBLICO, "Docente-RESERVADO": RESERVADO}
    try:
        opciones.salida.mkdir(parents=True, exist_ok=True)
        for nombre, patrones in paquetes.items():
            rutas = reunir(patrones)
            destino = opciones.salida / f"ProgramacionII-{nombre}-{opciones.version}.zip"
            with ZipFile(destino, mode="x", compression=ZIP_DEFLATED) as paquete:
                for ruta in rutas:
                    paquete.write(CURSO / ruta, Path("ProgramacionII") / ruta)
            print(f"{destino.name}: {len(rutas)} archivos")
    except OSError as error:
        parser.exit(1, f"No se pudo crear el paquete. {error}\n")


if __name__ == "__main__":
    main()
