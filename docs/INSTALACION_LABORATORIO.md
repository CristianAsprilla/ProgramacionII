# Instalar Programación II en el laboratorio

El curso usa **Python 3.15** y la biblioteca estándar. Instala `uv` y una
versión de PyCharm que admita esa rama, como PyCharm 2026.3. Cada estudiante
trabaja en una copia local y editable del curso, con su propia `.venv`.
[Instalar uv](https://docs.astral.sh/uv/getting-started/installation/)
[Compatibilidad de Python en PyCharm](https://www.jetbrains.com/help/pycharm/python.html)

## Piloto en una sola máquina

1. Usa una cuenta normal de estudiante en una máquina representativa del
   laboratorio. Instala PyCharm y `uv` conforme al procedimiento del colegio.
   En la primera preparación, deja disponible Python 3.15. `uv sync` puede
   descargarlo si hace falta o usar un intérprete 3.15 ya instalado.
2. **Extrae el ZIP piloto** y abre la carpeta `ProgramacionII` con **File →
   Open**. Desde la terminal de PyCharm, situada en esa carpeta, ejecuta:

   ```bash
   uv sync --locked
   uv run --locked python herramientas/comprobar_instalacion.py
   ```

3. En PyCharm selecciona el intérprete existente de `.venv`. En Windows es
   `.venv/Scripts/python.exe`. En Linux y macOS es `.venv/bin/python`.
   Abre `lesson_02_ambiente_desarrollo/theory_task/main.py` y pulsa **Run**.
   Debe aparecer `Hola, mundo!`.
   [Seleccionar un intérprete en PyCharm](https://www.jetbrains.com/help/pycharm/configuring-python-interpreter.html)
4. Abre el ejercicio `lesson_02_ambiente_desarrollo/output_task_holamundo`,
   completa `main.py` según `task.md` y ejecútalo. Comprueba que puedes
   guardar y enviar el archivo por el canal previsto. Para el piloto, utiliza
   un identificador ficticio y revisa que el docente pueda recuperar el `.py`.
5. Con Python instalado, repite en una copia limpia con
   `uv sync --locked --offline`. Continúa con la instalación general cuando
   el piloto pueda preparar la `.venv`, pasar las tres pruebas y realizar una entrega.

## Distribuir al resto del grupo

### Opción A. Abrir como proyecto normal

Comparte el ZIP de fuentes por el canal que use el colegio. Cada estudiante
extrae su copia, abre la carpeta local y sigue `INICIO.md`. Puede usar el
editor, **Run**, el depurador y `unittest` desde la terminal. El equipo de
informática puede preparar PyCharm, `uv` y Python en las máquinas antes de
la primera clase. Crea la `.venv` en cada copia del proyecto, después de extraer el ZIP.

Para generar un ZIP de fuentes desde una revisión nueva del curso:

```bash
uv run --locked python herramientas/empaquetar_piloto.py outputs/programacionii-laboratorio/ProgramacionII-Piloto.zip
```

Usa un nombre nuevo para cada versión de la entrega. El empaquetador incluye
las lecciones, los proyectos y la comprobación de instalación. Las claves de
los cuestionarios, la planilla y el corrector quedan fuera de ese archivo.

### Opción B. Importar como curso de JetBrains Academy

Instala el plugin en la máquina piloto y en el equipo docente. Usa
el ZIP del curso interactivo, `ProgramacionII-Academy-2026-12-24.1.zip`.
Para actualizarlo desde el proyecto de autor, usa **Create Course Archive**
en PyCharm. En una cuenta de estudiante, abre
**My Courses → Open Course from Disk** y selecciona ese archivo. Si el
equipo ya tenía una versión anterior, PyCharm avisa que el curso existe.
Elige **Create New** para usar la nueva. **Open Existing** abre la anterior.

Después de importar, ejecuta siempre estos comandos en la terminal, desde la
raíz del curso. PyCharm puede proponer otra versión instalada, como Python
3.14, y crear la `.venv` con ella. El primer comando la reemplaza por una
con Python 3.15.

```bash
uv sync --locked
uv run --locked python herramientas/comprobar_instalacion.py
```

Comprueba que la barra inferior de PyCharm muestre Python 3.15. Si no,
vuelve a seleccionar la `.venv` del curso como intérprete.

Prueba **Check** con el ejercicio `Hola, mundo`: verifica que detecta la
plantilla inicial y que acepta el saludo correcto. Abre también una lección
con diagrama y comprueba que su imagen se ve. Selecciona el ZIP directamente
en el diálogo de JetBrains Academy.
[Exportación de cursos de JetBrains](https://www.jetbrains.com/academy/teaching/)
[Abrir un curso desde disco](https://plugins.jetbrains.com/plugin/10081-jetbrains-academy/docs/learner-start-guide.html?section=Kotlin+Course+mp)

## Equipo docente

Usa Docker solo en el equipo que ejecutará el corrector. Carga la imagen
`python:3.15-slim` y prueba un lote con dos entregas ficticias, una completa
y otra con un caso límite incorrecto. Comprueba las filas del CSV y abre
la planilla para completar los otros criterios. La [guía de evaluación
docente](EVALUACION_DOCENTE.md) describe la estructura de entrega y el comando.
