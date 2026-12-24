"""Calcula el criterio de funcionamiento de un lote de entregas Python."""

import argparse
import ast
import csv
import json
import re
import shutil
import subprocess
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory, TemporaryFile
from threading import Event, Timer
from uuid import uuid4


CURSO = Path(__file__).resolve().parent.parent
PROYECTOS = {
    "P1": "course_guided_project_i_basico",
    "P2": "course_guided_project_ii_control",
    "P3": "course_guided_project_iii_colecciones",
}
ID_ESTUDIANTE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}")
MAX_ARCHIVO = 256 * 1024
MAX_SALIDA = 64 * 1024
SEGUNDOS = 15

# Se ejecuta dentro del contenedor, junto a las pruebas del curso. El código de la
# entrega comparte este proceso, así que el anfitrión valida todo lo que imprime.
VERIFICADOR = """
import contextlib
import json
import unittest


class Descartar:
    def write(self, texto):
        return len(texto)

    def flush(self):
        pass


with contextlib.redirect_stdout(Descartar()), contextlib.redirect_stderr(Descartar()):
    cargador = unittest.TestLoader()
    pruebas = cargador.discover("tests")
    informe = unittest.TextTestRunner(stream=Descartar(), verbosity=0).run(pruebas)

omitidas = len(informe.skipped) + len(informe.expectedFailures) + len(informe.unexpectedSuccesses)
fallidas = sorted({caso.id().split(" (", 1)[0] for caso, _ in informe.failures + informe.errors})
completas = not cargador.errors and not omitidas
print(json.dumps({"fallidas": fallidas, "total": informe.testsRun if completas else 0}))
"""


def buscar_actividad(identificador):
    unidad, _, actividad = identificador.partition("-")
    if not re.fullmatch(r"[A-Za-z0-9_]+", actividad):
        raise ValueError(f"ID de actividad inválido: {identificador}")
    if unidad in PROYECTOS:
        rutas = [CURSO / PROYECTOS[unidad]]
    elif re.fullmatch(r"L(?:0[1-9]|1[0-5])", unidad):
        rutas = list(CURSO.glob(f"lesson_{unidad[1:]}_*"))
    else:
        rutas = []
    if len(rutas) != 1:
        raise ValueError(f"Actividad desconocida: {identificador}")
    directorio = rutas[0] / actividad
    info = directorio / "task-info.yaml"
    if not info.is_file():
        raise ValueError(f"Actividad desconocida: {identificador}")
    tipo = re.search(r"^type:\s*(\w+)\s*$", info.read_text(encoding="utf-8"), re.M)
    if not tipo or tipo[1] not in {"edu", "output"}:
        raise ValueError("Esta actividad se califica con la rúbrica docente.")
    return directorio, tipo[1]


def archivos_requeridos(actividad):
    """Usa los módulos del curso para identificar archivos de la entrega."""
    archivos = {ruta.relative_to(actividad.parent) for ruta in actividad.glob("*.py")}
    pendientes = list(archivos)
    while pendientes:
        archivo = pendientes.pop()
        arbol = ast.parse((actividad.parent / archivo).read_text(encoding="utf-8"))
        for nodo in ast.walk(arbol):
            if not isinstance(nodo, ast.ImportFrom) or nodo.level or not nodo.module:
                continue
            partes = nodo.module.split(".")
            if len(partes) == 3 and partes[0] == actividad.parent.name:
                partes = partes[1:]
            if len(partes) != 2 or partes[1] != "main":
                continue
            candidato = Path(partes[0]) / "main.py"
            if candidato not in archivos and (actividad.parent / candidato).is_file():
                archivos.add(candidato)
                pendientes.append(candidato)
    return sorted(archivos)


def copiar_entrega(origen, destino, actividad, archivos):
    for relativo in archivos:
        if relativo.parent == Path(actividad):
            entrada = origen / relativo.name if origen.is_dir() else origen
            if origen.is_file() and relativo.name != "main.py":
                raise ValueError(f"Falta {relativo.name}. La entrega necesita una carpeta.")
        else:
            entrada = origen / relativo if origen.is_dir() else None
        if entrada is None or not entrada.is_file():
            raise ValueError(f"Falta {relativo.as_posix()}.")
        if entrada.is_symlink() or (origen.is_dir() and any(
            padre.is_symlink() for padre in entrada.parents if padre == origen or origen in padre.parents
        )):
            raise ValueError(f"Revisa el enlace en {relativo.as_posix()}.")
        if entrada.stat().st_size > MAX_ARCHIVO:
            raise ValueError(f"{relativo.as_posix()} supera 256 KiB.")
        salida = destino / relativo
        salida.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(entrada, salida)


def verificar_docker(imagen):
    comando = ["docker", "image", "inspect", imagen, "--format", "{{.Id}}"]
    try:
        proceso = subprocess.run(comando, capture_output=True, text=True, timeout=12, check=True)
    except FileNotFoundError as error:
        raise ValueError("Instala o habilita Docker y prepara la imagen de Python.") from error
    except subprocess.CalledProcessError as error:
        raise ValueError(f"Docker no puede abrir la imagen local {imagen}. {error.stderr.strip()}") from error
    except subprocess.TimeoutExpired as error:
        raise ValueError("Docker no respondió al comprobar la imagen.") from error
    return proceso.stdout.strip()


def nombres_de_pruebas(actividad):
    """Lista las pruebas del curso sin importar código de la entrega."""
    nombres = []
    for ruta in sorted((actividad / "tests").glob("test*.py")):
        for clase in ast.parse(ruta.read_text(encoding="utf-8")).body:
            if isinstance(clase, ast.ClassDef):
                nombres += [f"{ruta.stem}.{clase.name}.{metodo.name}" for metodo in clase.body
                            if isinstance(metodo, ast.FunctionDef) and metodo.name.startswith("test")]
    return nombres


def ejecutar(directorio, actividad, imagen, programa, entrada=b""):
    """Ejecuta el programa aislado y devuelve su código y salida, o None si superó un límite."""
    nombre = f"programacionii-{uuid4().hex}"
    comando = [
        "docker", "run", "--rm", "--interactive", "--name", nombre, "--pull=never",
        "--network=none", "--read-only", "--cap-drop=ALL",
        "--security-opt=no-new-privileges", "--user=65534:65534",
        "--pids-limit=32", "--memory=128m", "--cpus=1", "--log-driver=none",
        "--tmpfs", "/tmp:rw,noexec,nosuid,nodev,size=16m,mode=1777",
        "--mount", f"type=bind,source={directorio},target=/entrega,readonly",
        "--workdir", f"/entrega/{actividad.as_posix()}", "--env",
        f"PYTHONPATH=/entrega:/entrega/{actividad.parent.as_posix()}",
        imagen, "python", "-B", *programa,
    ]
    interrumpida = Event()
    with TemporaryFile() as archivo:
        archivo.write(entrada)
        archivo.seek(0)
        with subprocess.Popen(comando, stdin=archivo, stdout=subprocess.PIPE,
                              stderr=subprocess.DEVNULL) as proceso:
            def detener():
                interrumpida.set()
                # Con la salida llena, Docker no elimina el contenedor hasta que se cierra el cliente.
                proceso.kill()
                subprocess.run(["docker", "rm", "-f", nombre], capture_output=True, timeout=SEGUNDOS)

            temporizador = Timer(SEGUNDOS, detener)
            temporizador.start()
            try:
                salida = proceso.stdout.read(MAX_SALIDA + 1)
                if len(salida) > MAX_SALIDA:
                    detener()
                codigo = proceso.wait()
            finally:
                temporizador.cancel()
    return None if interrumpida.is_set() else (codigo, salida)


def normalizar(texto):
    return texto.replace(b"\r\n", b"\n").replace(b"\r", b"\n")


def evaluar_salida(actividad, codigo, salida):
    esperado = (actividad / "tests/output.txt").read_bytes()
    if codigo:
        return {"aprobadas": 0, "total": 1, "evidencia": "El programa terminó con error."}
    if normalizar(salida) == normalizar(esperado):
        return {"aprobadas": 1, "total": 1, "evidencia": "Salida de referencia correcta."}
    return {"aprobadas": 0, "total": 1, "evidencia": "La salida difiere de la referencia."}


def evaluar_pruebas(actividad, codigo, salida):
    """Acepta solo un informe que coincide con las pruebas conocidas del curso."""
    revision = {"revision": "Revisar la carga o ejecución de la batería de pruebas."}
    nombres = nombres_de_pruebas(actividad)
    try:
        informe = json.loads(salida)
    except (ValueError, RecursionError):
        return revision
    if codigo or not nombres or not isinstance(informe, dict) or informe.keys() != {"fallidas", "total"}:
        return revision
    fallidas, total = informe["fallidas"], informe["total"]
    if type(total) is not int or total != len(nombres) or not isinstance(fallidas, list):
        return revision
    if any(fallida not in nombres for fallida in fallidas):
        return revision
    fallidas = sorted(set(fallidas))
    aprobadas = total - len(fallidas)
    evidencia = f"{aprobadas}/{total} pruebas aprobadas."
    if fallidas:
        evidencia += f" Revisar {', '.join(nombre.rsplit('.', 1)[-1] for nombre in fallidas[:3])}."
    return {"aprobadas": aprobadas, "total": total, "evidencia": evidencia}


def calificar(entrada, actividad, tipo, imagen, archivos):
    with TemporaryDirectory(prefix="programacionii-") as ruta:
        directorio = Path(ruta)
        directorio.chmod(0o755)
        ruta_actividad = Path(actividad.parent.name) / actividad.name
        try:
            copiar_entrega(entrada, directorio / ruta_actividad.parent, actividad.name, archivos)
        except (OSError, ValueError) as error:
            return {"revision": str(error)}
        # La salida esperada se queda en el anfitrión para que la entrega no pueda leerla.
        if tipo == "edu":
            shutil.copytree(actividad / "tests", directorio / ruta_actividad / "tests",
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        for archivo in directorio.rglob("*"):
            archivo.chmod(0o755 if archivo.is_dir() else 0o644)
        if tipo == "output":
            datos = (actividad / "tests/input.txt").read_bytes() + b"\n"
            ejecucion = ejecutar(directorio, ruta_actividad, imagen, ["main.py"], datos)
        else:
            ejecucion = ejecutar(directorio, ruta_actividad, imagen, ["-c", VERIFICADOR])
    if ejecucion is None:
        return {"revision": "La ejecución superó el límite de tiempo o de salida."}
    # Docker usa 125 si no inicia el contenedor y 137 si lo detiene por memoria.
    if ejecucion[0] in {125, 137}:
        return {"revision": "Docker no inició la entrega o la detuvo por un límite."}
    evaluar = evaluar_salida if tipo == "output" else evaluar_pruebas
    return evaluar(actividad, *ejecucion)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("actividad", help="ID de la pestaña Rubricas, por ejemplo P2-reto_individual.")
    parser.add_argument("entregas", type=Path, help="Directorio con un .py o una carpeta por estudiante.")
    parser.add_argument("--imagen", default="python:3.15-slim", help="Imagen local de Docker.")
    parser.add_argument("--salida", type=Path, required=True, help="Archivo CSV nuevo.")
    opciones = parser.parse_args()

    try:
        actividad, tipo = buscar_actividad(opciones.actividad)
        archivos = archivos_requeridos(actividad)
        entradas = [
            (entrada.stem if entrada.is_file() else entrada.name, entrada)
            for entrada in sorted(opciones.entregas.iterdir())
            if entrada.is_dir() or entrada.suffix.lower() == ".py"
        ]
        if not entradas:
            raise ValueError("La carpeta no contiene entregas .py ni carpetas de estudiantes.")
        if any(not ID_ESTUDIANTE.fullmatch(nombre) or entrada.is_symlink() for nombre, entrada in entradas):
            raise ValueError("Usa identificadores como EST-01 y archivos o carpetas sin enlaces.")
        if len({nombre.casefold() for nombre, _ in entradas}) != len(entradas):
            raise ValueError("Hay identificadores duplicados en el lote.")
        if opciones.salida.exists():
            raise ValueError("El archivo de salida ya existe. Selecciona otro nombre.")
        imagen = verificar_docker(opciones.imagen)
        resultados = []
        for nombre, entrada in entradas:
            resultado = calificar(entrada, actividad, tipo, imagen, archivos)
            if "revision" in resultado:
                puntos = ""
                evidencia = resultado["revision"]
                estado = "Revisar"
            else:
                total = resultado["total"]
                puntos = (800 * resultado["aprobadas"] + total) // (2 * total)
                evidencia = resultado["evidencia"]
                # En unittest la entrega comparte proceso con las pruebas y podría falsificar el informe.
                estado = "Pruebas ejecutadas" if tipo == "output" else "Provisional"
            resultados.append([nombre, opciones.actividad, puntos, "", "", "", evidencia, estado])
        with opciones.salida.open("x", newline="", encoding="utf-8-sig") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["ID estudiante", "ID actividad", "Funcionamiento", "Diseño", "Pruebas",
                               "Explicación", "Evidencia breve", "Estado automático"])
            escritor.writerows(resultados)
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"{error}\n")
    resumen = Counter(fila[-1] for fila in resultados)
    print(f"{len(resultados)} entregas. {len(resultados) - resumen['Revisar']} con puntaje, "
          f"{resumen['Revisar']} para revisar. CSV: {opciones.salida}")


if __name__ == "__main__":
    main()
