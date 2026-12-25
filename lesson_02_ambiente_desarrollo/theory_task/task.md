# Lección 2. Ambiente de desarrollo y primer programa

En esta lección vas a preparar el intérprete de Python, encontrar tu carpeta de trabajo en la terminal y ejecutar tu primer programa.

## 1. Intérprete, editor y entorno

El **intérprete de Python** lee y ejecuta tu programa. **PyCharm** es un entorno de desarrollo integrado (IDE) que reúne el editor, la consola y el depurador. Un **entorno virtual** guarda el intérprete y los paquetes de un proyecto. Así puedes usar la misma configuración que el resto del laboratorio.

Las funciones básicas de PyCharm son gratuitas. Los ejercicios del curso usan la biblioteca estándar. [Información sobre PyCharm](https://www.jetbrains.com/help/pycharm/unified-pycharm.html) Con PyCharm, JetBrains Academy y `uv` puedes completar las actividades. Si el equipo del colegio ya está preparado, verifica el entorno antes de instalar algo.

## 2. Prepara el entorno del curso

1. Si recibiste el ZIP de fuentes, extráelo y abre la carpeta del curso con **File → Open**. Si recibiste un archivo de curso de JetBrains Academy, usa **My Courses → Open Course from Disk**. Los siguientes pasos se realizan en la carpeta de trabajo del curso.
2. Abre la ventana **Terminal** de PyCharm. Ubícate en la carpeta que contiene `pyproject.toml` y `.python-version`.
3. Ejecuta estos comandos. Esta edición del curso fija la rama **Python 3.15**.

   ```bash
   uv sync --locked
   uv run --locked python --version
   uv run --locked python herramientas/comprobar_instalacion.py
   ```

   No omitas este paso aunque PyCharm ya haya creado un entorno al abrir el curso, porque puede haber usado otra versión de Python. `uv sync --locked` lo reemplaza por uno con Python 3.15.

   El segundo comando muestra `Python 3.15.x`, donde `x` identifica la revisión instalada. El último ejecuta tres pruebas y termina con `OK` si el entorno está listo.

4. Comprueba que **Python Interpreter** en PyCharm apunte a la `.venv` del curso. Si el IDE te pide seleccionar un intérprete, el archivo es `.venv/Scripts/python.exe` en Windows o `.venv/bin/python` en Linux y macOS.

Si `uv` no aparece en la terminal, consulta la [guía oficial de instalación de uv](https://docs.astral.sh/uv/getting-started/installation/) o avisa a quien administra el laboratorio. La primera preparación puede requerir conexión para obtener Python. En equipos ya preparados, puedes usar `uv sync --locked --offline`.

## 3. Ejecuta tu primer programa

En el ejercicio «Ejercicio: primer programa en Python» abre `main.py`. Dentro del bloque indicado, escribe la instrucción de salida:

```python
print("Hola, mundo")
```

Usa **Run** para ejecutar el programa y mira el resultado en la consola. Debes ver una sola línea:

```text
Hola, mundo
```

Si abriste el curso con JetBrains Academy, pulsa **Check** en el panel **Task**. **Run** ejecuta lo que escribiste y te permite observar la salida. **Check** compara esa salida con la que pide la actividad. Si falla, revisa las mayúsculas, la coma y el espacio antes de volver a comprobar.

También puedes ejecutar el archivo desde la terminal. Desde la raíz del curso, usa:

```bash
uv run --locked python lesson_02_ambiente_desarrollo/output_task_holamundo/main.py
```

## 4. Ubícate en la terminal

| Acción | Windows (PowerShell) | Linux o macOS |
| --- | --- | --- |
| Ver la carpeta actual | `Get-Location` | `pwd` |
| Listar archivos | `dir` | `ls` |
| Entrar en una carpeta | `cd carpeta` | `cd carpeta` |
| Crear una carpeta | `mkdir nueva` | `mkdir nueva` |

Si un comando dice que no encuentra el archivo, comprueba primero en qué carpeta estás. `cd ..` sube al directorio anterior. Escribe entre comillas una ruta que contiene espacios.

## 5. Qué hacen uv y pip

`uv` prepara el entorno, usa la versión de Python fijada por el curso y registra las dependencias en `uv.lock`. `pip` sirve para instalar paquetes de Python en proyectos que usan ese gestor. En las actividades de esta edición no necesitas instalar paquetes adicionales.

Python 3.10 introdujo `match/case`. En las actividades de versiones verás ese número como ejemplo de un mínimo de compatibilidad. Para ejecutar el curso en tu laboratorio, usa el entorno Python 3.15 descrito arriba.

- [Descarga de PyCharm](https://www.jetbrains.com/pycharm/download/)
- [Tutorial oficial de Python en español](https://docs.python.org/es/3/tutorial/index.html)
