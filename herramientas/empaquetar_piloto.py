"""Crea un ZIP estudiantil para abrir el curso como proyecto de PyCharm."""

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


CURSO = Path(__file__).resolve().parent.parent
ARCHIVOS_COMUNES = (
    ".gitignore", ".courseignore", ".python-version", ".noai", "pyproject.toml", "uv.lock",
    "INICIO.md", "LICENSE", "COLABORADORES.md", "course-info.yaml",
    "herramientas/comprobar_instalacion.py",
)
EXTENSIONES = {".jpg", ".jpeg", ".md", ".png", ".py", ".txt", ".yaml"}
METADATOS_DE_AUTOR = {"lesson-remote-info.yaml", "task-info.yaml", "task-remote-info.yaml"}


def archivos_estudiantiles():
    yield from map(Path, ARCHIVOS_COMUNES)
    if (CURSO / "requirements.txt").is_file():
        yield Path("requirements.txt")
    for patron in ("lesson_[0-9][0-9]_*/lesson-info.yaml", "course_guided_project_*/lesson-info.yaml"):
        for leccion in sorted(CURSO.glob(patron)):
            for ruta in sorted(leccion.parent.rglob("*")):
                relativa = ruta.relative_to(CURSO)
                if any(parte.startswith(".") or parte == "__pycache__" for parte in relativa.parts):
                    continue
                if ruta.is_file() and ruta.suffix in EXTENSIONES and ruta.name not in METADATOS_DE_AUTOR:
                    yield relativa


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("salida", type=Path, help="Ruta de un archivo ZIP nuevo.")
    opciones = parser.parse_args()
    archivos = sorted(set(archivos_estudiantiles()))
    for archivo in archivos:
        ruta = CURSO / archivo
        if not ruta.is_file() or ruta.resolve() != ruta:
            parser.exit(1, f"No se puede incluir el archivo del curso {archivo}.\n")

    try:
        opciones.salida.parent.mkdir(parents=True, exist_ok=True)
        with ZipFile(opciones.salida, mode="x", compression=ZIP_DEFLATED) as paquete:
            for archivo in archivos:
                paquete.write(CURSO / archivo, Path("ProgramacionII") / archivo)
    except OSError as error:
        parser.exit(1, f"No se pudo crear el ZIP. {error}\n")
    print(f"ZIP estudiantil: {opciones.salida} ({len(archivos)} archivos)")


if __name__ == "__main__":
    main()
