# Abre Programación II en PyCharm

1. Extrae el ZIP en una carpeta de trabajo donde puedas guardar cambios.
2. En PyCharm, usa **File → Open** y selecciona la carpeta `ProgramacionII`
   que contiene `pyproject.toml` y `.python-version`.
3. En la terminal de PyCharm, desde esa carpeta, ejecuta:

   ```bash
   uv sync --locked
   uv run --locked python herramientas/comprobar_instalacion.py
   ```

   Si todo está listo, al final verás `Ran 3 tests` y `OK`. Comprueba que el
   intérprete mostrado esté dentro de `.venv` y use Python 3.15.
4. Para usar el botón **Run** del editor, selecciona la `.venv` del curso en
   el selector **Python Interpreter**. Si PyCharm no la detecta, agrega un
   intérprete local y selecciona `.venv/Scripts/python.exe` en Windows o
   `.venv/bin/python` en Linux y macOS.

El laboratorio necesita PyCharm y `uv` instalados. En la primera preparación,
`uv` puede descargar Python 3.15 si el equipo todavía no lo tiene. Cuando
Python está disponible, puedes usar `uv sync --locked --offline`.
[Instalación de uv](https://docs.astral.sh/uv/getting-started/installation/)

**Si importaste el curso con JetBrains Academy**, haz también los pasos 3 y 4.
PyCharm puede crear la `.venv` con otra versión de Python al importarlo.
`uv sync --locked` la reemplaza por una con Python 3.15.

## Tu primer ejercicio

En `lesson_02_ambiente_desarrollo/output_task_holamundo` abre `task.md`
y completa `main.py`. Ejecuta el archivo desde PyCharm. La salida debe
coincidir con `tests/output.txt`.

En un curso importado con JetBrains Academy puedes usar **Check** desde el
panel del ejercicio. En el proyecto abierto como carpeta puedes usar
**Run** y la terminal. Por ejemplo, para ejecutar las pruebas del reto de
asistencia después de resolverlo:

```bash
cd course_guided_project_ii_control/reto_individual
uv run --locked python -m unittest discover -s tests
```

**Para entregar un ejercicio**, guarda `main.py` y envíalo por el canal que
indique tu docente. Las actividades usan la biblioteca estándar de Python.
