# Traspaso de Programación II

## Estado al 24 de diciembre de 2026

El trabajo local está verificado y organizado en commits en la rama `chore/programacion-ii-cierre`, creada desde `main` en `80c9c6c`. La rama está en GitHub y su revisión se sigue en el [PR 1](https://github.com/CristianAsprilla/ProgramacionII/pull/1) hacia `main`. Los tres paquetes compartibles están en la versión preliminar [v2026.12.24.1](https://github.com/CristianAsprilla/programacion-ii-curso/releases/tag/v2026.12.24.1) de `programacion-ii-curso`, un repositorio **privado** por ahora. El paquete reservado no se subió. Falta enviar la actualización a Marketplace.

### Archivos de la entrega

Se generan en el equipo de autor y quedan fuera de Git.

| Archivo en `outputs/` | Uso | SHA-256 |
| --- | --- | --- |
| `programacionii-academy/ProgramacionII-Academy-2026-12-24.1.zip` | Importar en PyCharm o enviar a Marketplace | `8bb4caf3efe0e5c9e57cbcd54bac41fc638e597ab722ac98593d35db4ee100dd` |
| `publicacion/ProgramacionII-Estudiante-PyCharm-2026-12-24.1.zip` | Abrir como carpeta, sin Academy | `bcd839e4534ec381ae838aaef26d9d106124dce16c339a6323c54d05b3ae38e5` |
| `publicacion/ProgramacionII-Docente-Publico-2026-12-24.1.zip` | Guías, presentaciones, criterios y curso | `c0cdaa24e94b6d72f8090af47b4aa726df5c99183fa2cca1ce190fe43120ac18` |
| `publicacion/ProgramacionII-Docente-RESERVADO-2026-12-24.1.zip` | Soluciones y planilla con claves. **No publicar** | `6422e804074903b77fb5f9c88dd6b323e3f8084f0d8ff55c1677b896347e58ac` |
| `programacionii-academy/ProgramacionII-Academy-Piloto-2026-12-09.zip` | Piloto anterior, conservado sin cambios | `03850c28f5c7dc367b032d6c84cd6b5a4005326e56b97e2e37fa184fe2052048` |

Los paquetes `2026-12-24.1` reemplazan a los `2026-12-24`. La versión v2026.12.24 se conserva como historial y no debe usarse con estudiantes.

### Ajustes de JetBrains Academy

`course-info.yaml` tiene dos ajustes que viajan en el ZIP. Se comprobaron en la interfaz de PyCharm 2026.3.2 con el complemento 2026.10.

- `solutions_hidden: true` oculta **Peek Solution** hasta que la actividad se resuelve. Las soluciones de práctica siguen cifradas dentro del ZIP. Las tres de evaluación no van.
- `disabled_features` con `ai-completion` apaga el autocompletado con IA en el proyecto. PyCharm lo guarda en `.idea/workspace.xml` al cerrarse. Si el primer cierre es abrupto, se pierde. `ai-hints` está declarado, pero esta versión del complemento no lo aplica y **Get Hint** sigue visible.

El panel de cuestionarios no declara la codificación y a veces daña las tildes de las opciones. Por eso las opciones usan entidades HTML, como `&oacute;`. Mantén esa forma al editarlas.

En las pruebas, `assertEqual` recibe primero el valor esperado y después el obtenido. PyCharm los muestra en ese orden como **Expected** y **Actual**.

### Qué falta

1. Revisar y fusionar el PR 1. El repositorio no tiene comprobaciones automáticas.
2. Hacer público `programacion-ii-curso` y quitar la marca de versión preliminar después del paso 4. Mientras sea privado, solo descargan los colaboradores invitados.
3. Enviar la actualización de la ficha 37186 y confirmar que se recibió.
4. Hacer el piloto en un equipo del colegio.

El corrector tiene un límite conocido. En las tareas `unittest`, la entrega comparte proceso con las pruebas y podría falsificar el informe. El CSV marca esos puntajes como **Provisional** y el docente debe leer el código.

Las instrucciones vigentes para trabajar en el proyecto son las de AGENTS.md. Usa identificadores de credenciales y configuración en inglés. El contenido educativo y la comunicación con el docente van en español.

## Qué es el proyecto

Curso de Python de Programación de Computadoras para undécimo grado del Bachillerato en Tecnología Informática de Panamá. Sigue el programa de MEDUCA, con cuatro horas de dedicación indicadas en la ficha. El plan oficial es el mínimo. Se pueden incorporar temas y prácticas complementarias.

| Trimestre | Lecciones | Proyecto guiado |
| --- | --- | --- |
| I | Historia y paradigmas, ambiente de desarrollo, comentarios e identificadores, variables y tipos, operadores y entrada/salida | Tarjeta de presentación |
| II | Condicionales, ciclos, funciones, subrutinas y uso crítico de IA generativa | Calculadora de notas |
| III | Vectores, matrices, listas dinámicas, pilas y diccionarios | Inventario escolar |

- El curso tiene **15 lecciones, 3 proyectos y 184 actividades**. Hay 84 talleres `edu`, 22 ejercicios `output`, 60 cuestionarios y 18 lecturas o introducciones.
- El título de JetBrains Marketplace es **Computer Programming II**. El curso sigue en español. Para la ficha se preparó una frase de apertura en inglés de acuerdo con la lista de revisión de JetBrains.
- El alumnado trabaja en PyCharm con JetBrains Academy, Python 3.15 y `uv`. Puede completar el material sin un asistente de IA. La lección sobre IA trae código para analizar y verificar.
- El docente puede recibir archivos `.py` por cualquier canal. No hay una dependencia de Studio. El corrector automatiza hasta 400 puntos de funcionamiento. Diseño, pruebas propias y explicación se califican con 200 puntos cada uno. El colegio aplica su propia fórmula y redondeo para convertir el total sobre 1000.
- Hay tres retos individuales supervisados. Sus soluciones de referencia se conservan en el material docente reservado.
- Los diagramas deben explicar qué cambia en el programa, incluir texto alternativo y preguntas de predicción. Los visuales propios tienen variantes para tema claro y oscuro donde corresponde. El retrato de Guido van Rossum es de Daniel Stroud, con atribución y licencia CC BY-SA 4.0 en la actividad.

Consulta la [cobertura de MEDUCA](COBERTURA_MEDUCA.md), el [plan de acción](PLAN_ACCION_PROGRAMACION_II.md), la [revisión visual y editorial](PLAN_REVISION_VISUAL_Y_EDITORIAL.md) y las guías de [instalación](INSTALACION_LABORATORIO.md), [evaluación](EVALUACION_DOCENTE.md) y [Marketplace](../MARKETPLACE.md).

## Reglas para los commits

Las configuraciones del IDE, metadatos remotos, cachés, credenciales, datos escolares, respuestas reservadas y el XLSX con claves deben quedar fuera de cualquier commit que vaya a un remoto público. `.gitignore` excluye `outputs/`, `course-remote-info.yaml` y los parches de `docs/soluciones_autor/`. Los parches existen solo en el equipo de autor y en el paquete reservado: guarda una copia de respaldo.

Prepara los commits con rutas explícitas. Mantén juntos los enunciados, las plantillas, los marcadores y las pruebas relacionadas. Los directorios `--archive=` y `--output=` de una ejecución antigua del IDE solo contienen carpetas vacías. La rama local `marketplace`, en `eb35bf1`, sigue marcada como trabajo en progreso.

## Parches de autor

Los parches de `docs/soluciones_autor/` sustituyen partes de las plantillas en copias temporales. En la copia de autor, cada `offset` y `length` se mide en unidades UTF-16 sobre el código resuelto. El `placeholder_text` debe reconstruir exactamente el fragmento de la plantilla de estudiante. Al corregir títulos o metadatos con el IDE, hay que volver a probar los parches.

Los ocho conflictos anteriores están resueltos y los seis parches se aplican al curso vigente. Compruébalo después de cada cambio en una ficha o plantilla. Aplica los parches en una copia temporal, nunca en la rama activa.

```bash
for parche in docs/soluciones_autor/*.patch; do
  printf '\n%s\n' "$parche"
  git apply --check "$parche"
done
```

El ZIP de Academy se genera desde la copia con las 103 soluciones de práctica. Para la copia de verificación docente agrega también las tres soluciones reservadas. El procedimiento está en [Soluciones de autor](soluciones_autor/README.md).

## Cómo probar

### Instalación y ejercicios

```bash
uv sync --locked
uv run --locked python herramientas/comprobar_instalacion.py
```

Para una actividad, abre la terminal **en su carpeta**. Por ejemplo, `lesson_02_ambiente_desarrollo/edu_task_configurarpycharm` tiene un `tests/` propio.

```bash
uv run --locked python -m unittest discover -s tests
```

Para la comprobación total prepara las copias de autor y ejecuta este comando desde la raíz.

```bash
uv run --locked python herramientas/verificar_curso.py "$docente"
```

El resultado de referencia es **106 actividades de programación y 427 casos** aprobados. Los tres proyectos usan importaciones con el nombre completo de su carpeta. Se mantiene la ejecución como módulo desde la carpeta del proyecto para quienes ya la usan. Desde la raíz, el segundo proyecto puede ejecutarse con `uv run --locked python -m course_guided_project_ii_control.third_task.main` después de resolver los pasos previos.

JetBrains Academy compara toda la salida, incluido el salto de línea final. El verificador de autor reproduce esa comparación. También mantiene abierta la entrada como el IDE. Para los ejercicios que leen varias líneas, respeta el marcador `FIN` cuando lo indique la consigna. Conserva las claves y los resultados esperados salvo cuando se corrija intencionalmente una contradicción.

### PyCharm y ZIP

1. En la copia docente, configura la `.venv` de Python 3.15. En la raíz del árbol **Course**, haz clic derecho y abre **Course Creator → Check Selected Tasks**. Esta ruta gráfica completó el curso con **All tasks are solved correctly** en la revisión del piloto. El comando interno `validateCourse --tests=true` agotaba el tiempo porque esperaba, sin mostrarlo en la terminal, el aviso de confianza del proyecto. Con las rutas de la copia temporal registradas como confiables en un IDE aislado termina en unos 90 segundos. El 24 de diciembre aprobó las **106 actividades de programación**. Marca como fallidos los 60 cuestionarios porque no selecciona respuestas. Ocurre igual con el ZIP piloto, cuyos cuestionarios se aprobaron en la interfaz. Los cuestionarios nuevos se deben comprobar en PyCharm.
2. En la copia de autor para estudiantes, usa **Course Creator → Create Course Archive**. La opción **My Courses → Open Course from Disk** importa el archivo oficial. El ZIP normal generado por `herramientas/empaquetar_piloto.py` se abre como carpeta y sirve con Python o **Run**.
3. Importa el ZIP en un directorio vacío y verifica que abra con 18 unidades y 184 actividades. Prueba **Check** con la plantilla y una respuesta válida para «Hola, mundo» y una actividad `unittest`. Repite la secuencia de pasos en Inventario. Abre un cuestionario y comprueba diagramas y créditos en **Task**, en tema claro, oscuro y sin conexión.
4. Repite el recorrido en la máquina real del colegio. Desde la copia importada selecciona la `.venv` de `uv sync --locked` y ejecuta la comprobación de instalación. Registra la versión del IDE, del complemento y el entorno.

El ZIP piloto disponible es `outputs/programacionii-academy/ProgramacionII-Academy-Piloto-2026-12-09.zip`. También está en `/home/cristianasprilla/Downloads/` con el mismo nombre. Ambos se comprobaron con SHA-256 `03850c28f5c7dc367b032d6c84cd6b5a4005326e56b97e2e37fa184fe2052048`. Es un ZIP de JetBrains válido y probado **antes** de la última tanda de cambios editoriales. Las versiones antiguas de igual carpeta se conservan como historial.

### Corrector docente

El corrector necesita la imagen local `python:3.15-slim` y acceso a Docker. Utiliza ejemplos inventados. No es necesario recopilar nombres ni correos.

```bash
docker image inspect python:3.15-slim --format '{{.Id}}'
uv run --locked python herramientas/calificar_lote.py \
  P2-reto_individual /ruta/a/entregas-ficticias --salida /ruta/a/resultados-nuevos.csv
```

Prepara tres entregas ficticias, una correcta, una parcialmente correcta y otra incompleta. Comprueba que el CSV refleje puntuación, evidencia y estado de revisión. Prueba también un paso con dependencias como `P3-fourth_task`, entregando `main.py` y las carpetas `first_task`, `second_task` y `third_task` con sus `main.py`. Copia las primeras siete columnas del CSV a **Lote** desde B7 y completa los tres criterios manuales. Usa la fórmula de notas del colegio.

El 24 de diciembre se probó con nueve entregas ficticias y con las 106 soluciones de autor, todas con puntaje completo. También se probaron diez entregas hostiles que leían la respuesta, falsificaban el informe, inundaban la salida o terminaban con un código reservado. Ninguna obtuvo puntos, detuvo el lote ni dejó contenedores activos. La planilla se recalculó con los CSV resultantes.

## Material pendiente por entregar

| Entregable | Estado | Qué falta |
| --- | --- | --- |
| Revisión editorial y visual | Marcadores, cuestionarios y consignas corregidos. Se agregó el diagrama ausente de la lección 3. Los diez diagramas se vieron en PyCharm en tema claro y oscuro | Nada pendiente |
| Presentaciones | Cuatro PDF compilados y revisados, con [notas docentes](presentaciones/NOTAS_DOCENTES.md) | Nada pendiente |
| Evaluación | Planilla sincronizada, edición pública sin claves y corrector probado | Probarlo con un docente |
| Paquetes | Extraídos en carpetas limpias, con enlaces, pruebas e instalación comprobados. Publicados en el repositorio privado, salvo el reservado | Nada pendiente |
| Repositorio de distribución | `programacion-ii-curso` creado como privado, con la versión v2026.12.24.1 | Hacerlo público después de las pruebas |
| JetBrains Marketplace | Ficha **37186**, versión inicial enviada | Actualizar la ficha y confirmar la recepción |
| Piloto escolar | USB preparada con el piloto anterior | Copiar el ZIP nuevo y probar en el colegio |

Para enviar una revisión, consulta la [ficha de JetBrains](https://plugins.jetbrains.com/plugin/37186-programaci-n-ii/edit), la [lista de aprobación](https://github.com/jetbrains-academy/.github/blob/main/marketplace_checklist.md) y la [guía de actualizaciones](https://plugins.jetbrains.com/docs/marketplace/plugin-updates.html).
