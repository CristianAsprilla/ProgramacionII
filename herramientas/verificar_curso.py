"""Ejecuta las pruebas de programación en una copia resuelta del curso."""

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryFile


def ejecutar_salida(orden, tarea, entorno, entrada):
    # Academy envía el caso seguido de un salto de línea y deja stdin abierta.
    with TemporaryFile() as salida, TemporaryFile() as errores:
        with subprocess.Popen(
            orden,
            cwd=tarea,
            env=entorno,
            stdin=subprocess.PIPE,
            stdout=salida,
            stderr=errores,
            bufsize=0,
        ) as proceso:
            try:
                proceso.stdin.write((entrada + "\n").encode("utf-8"))
            except BrokenPipeError:
                pass
            try:
                codigo = proceso.wait(timeout=10)
            except subprocess.TimeoutExpired:
                proceso.kill()
                raise
        salida.seek(0)
        errores.seek(0)
        return subprocess.CompletedProcess(
            orden, codigo, salida.read().decode("utf-8"), errores.read().decode("utf-8")
        )


def comprobar(tarea):
    pruebas = tarea / "tests"
    entrada = pruebas / "input.txt"
    salida = pruebas / "output.txt"
    es_salida = salida.is_file()
    if es_salida:
        programa = ["main.py"]
    elif any(pruebas.glob("test*.py")):
        programa = ["-m", "unittest", "discover", "-s", "tests"]
    else:
        return None

    texto = entrada.read_text(encoding="utf-8") if entrada.is_file() else ""
    entorno = dict(
        os.environ,
        PYTHONDONTWRITEBYTECODE="1",
        PYTHONIOENCODING="utf-8",
        PYTHONPATH=str(tarea.parent.parent),
    )
    orden = [sys.executable, *programa]
    try:
        if es_salida:
            proceso = ejecutar_salida(orden, tarea, entorno, texto)
        else:
            proceso = subprocess.run(
                orden,
                cwd=tarea,
                env=entorno,
                input=texto,
                capture_output=True,
                encoding="utf-8",
                timeout=10,
            )
    except subprocess.TimeoutExpired:
        return 0, "La actividad superó los 10 segundos."

    if proceso.returncode:
        return 0, proceso.stderr.strip() or f"El proceso terminó con código {proceso.returncode}."
    if es_salida:
        esperada = salida.read_text(encoding="utf-8")
        obtenida = proceso.stdout.replace("\r\n", "\n").replace("\r", "\n")
        if obtenida != esperada:
            return 0, f"Salida esperada {esperada!r}. Salida obtenida {obtenida!r}."
        return 1, ""

    resumen = re.search(r"^Ran (\d+) tests?\b", proceso.stderr, re.MULTILINE)
    if resumen is None or int(resumen[1]) == 0:
        return 0, "No se ejecutaron pruebas de unittest."
    return int(resumen[1]), ""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("copia", type=Path, help="Raíz de la copia de autor con las soluciones aplicadas.")
    copia = parser.parse_args().copia.resolve()
    if not (copia / "course-info.yaml").is_file():
        parser.error("La carpeta indicada debe contener course-info.yaml.")

    aprobadas = fallidas = casos = 0
    unidades = sorted([*copia.glob("lesson_*"), *copia.glob("course_guided_project_*")])
    for unidad in unidades:
        for tarea in sorted(unidad.iterdir()):
            resultado = comprobar(tarea)
            if resultado is None:
                continue
            cantidad, error = resultado
            if error:
                fallidas += 1
                print(f"{tarea.relative_to(copia)}\n{error}\n")
            else:
                aprobadas += 1
                casos += cantidad

    print(f"{aprobadas} actividades aprobadas, {fallidas} fallidas, {casos} casos aprobados.")
    return 1 if fallidas or not aprobadas else 0


if __name__ == "__main__":
    sys.exit(main())
