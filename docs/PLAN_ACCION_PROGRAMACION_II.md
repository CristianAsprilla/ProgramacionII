# Plan de acción para Programación II

## Resultado esperado

Un docente de undécimo grado puede impartir el curso, preparar el laboratorio y evaluar entregas `.py` con el mismo material. Puede abrir el curso desde Marketplace o importar el ZIP de JetBrains Academy desde disco. El repositorio público de distribución ofrece versiones descargables, guías, ejercicios, rúbricas y presentaciones editables con su PDF listo para proyectar.

Las 15 lecciones, los tres proyectos y las 184 actividades inventariadas son el punto de partida. La [matriz de cobertura de MEDUCA](COBERTURA_MEDUCA.md) es el mínimo curricular. Los ejemplos, visuales y prácticas adicionales deben aportar una explicación o una evidencia que el alumno pueda producir con Python y el material del curso, sin depender de un asistente de IA.

## Próximas cinco horas disponibles

Son estimaciones de trabajo activo, repartibles entre sesiones. Si una tarea se extiende, se cierra una parte comprobable y se traslada el resto a la siguiente sesión. El objetivo del bloque es dejar resueltos o reproducidos los obstáculos principales, con un primer modelo visual y de presentación.

| Sesión | Tiempo | Trabajo | Cómo se sabe que quedó lista |
| --- | ---: | --- | --- |
| 1 | 45 min | Alinear la lección de instalación con Python 3.15, `uv` y el flujo de PyCharm. Contrastar **Run** con **Check** usando el primer programa. | Las instrucciones coinciden con [Inicio](../INICIO.md) y la [guía del laboratorio](INSTALACION_LABORATORIO.md). En una copia de prueba, el estudiante sabe qué ejecutar, dónde mirar la salida y cómo interpretar el resultado. |
| 2 | 70 min | Reproducir y corregir el contrato de `deshacer` en Inventario y comprobar el paso siguiente. Si aparece un fallo de integración, documentar su reproducción y resolver primero el camino principal. | La consigna, el ejemplo, la firma y las pruebas concuerdan. Se comprueba una operación reversible y el historial vacío, y se registra el resultado al pasar al menú. |
| 3 | 55 min | Corregir los 15 títulos visibles y hacer una primera pasada de español en las lecciones 1 a 3. Revisar nombres de tareas, preguntas, opciones, retroalimentación y textos editables. | Se leen bien en el árbol y el panel **Task** de PyCharm. Las claves de los cuestionarios y las salidas exactas se conservan salvo cambios intencionales verificados. El ejemplo de nombres en la lección 3 ya fue aclarado y sirve como referencia de estilo. |
| 4 | 65 min | Preparar una línea de tiempo propia para la lección 1. Documentar la fecha y el aporte de cada hito, incluir la cápsula de Guido y conectar el visual con una predicción o explicación corta. | La línea de tiempo se entiende en **Task** y evita presentar la historia como una sola cadena de lenguajes. La foto, si se incorpora, muestra el crédito y la licencia junto al texto. |
| 5 | 45 min | Esbozar una presentación piloto en LaTeX para la primera lección. Probar una plantilla sencilla con un ejemplo de código, la línea de tiempo y una actividad para el aula. | Hay un PDF de prueba y una fuente editable, o queda registrado el primer bloqueo reproducible de compilación. |
| Cierre | 20 min | Registrar cambios, pruebas hechas, aspectos pendientes y el siguiente paso. | Otra sesión puede retomar la tarea desde un archivo y una verificación concretos. |

## Etapas posteriores

### 1. Revisar los ejemplos y el español a fondo

- Avanzar por trimestre usando el [inventario visual y editorial](PLAN_REVISION_VISUAL_Y_EDITORIAL.md). Dar prioridad a lo que puede impedir instalar, entender o resolver una actividad. Luego revisar tildes, concordancia, tratamiento de tú, consistencia de términos y ejemplos escolares.
- Para cada unidad, contrastar teoría, ejemplo resuelto, consigna, plantilla, pruebas y rúbrica. Ejecutar los ejemplos que se presentan como ejecutables. Anotar el resultado esperado y el observado, probar un caso normal y uno límite cuando aplique y corregir las contradicciones. Comprobar en los proyectos que el resultado de un paso se puede usar en el siguiente.
- Cerrar cada trimestre con el estado de sus actividades, los casos que se probaron y las dudas por verificar en aula. Confirmar que se mantienen todas las competencias y evidencias de [MEDUCA](COBERTURA_MEDUCA.md).

### 2. Crear y colocar los recursos visuales

- Crear nosotros las líneas de tiempo, trazas y diagramas. En historia, cada hito lleva fecha, persona o equipo y problema que ayudó a resolver. En código, cada visual explica qué cambia, qué se conserva o qué resultado conviene predecir.
- Capturar la versión vigente de PyCharm después de ajustar el procedimiento. Continuar con los diagramas de asignación, decisiones y retorno de funciones. Reutilizar las imágenes de entrada y salida, ciclos, objetos compartidos, matrices y pilas con preguntas nuevas que hagan leer la figura.
- Para las fotografías externas, conservar título, autor, fuente y licencia e indicar si hubo cambios. Empaquetar las imágenes en el curso con texto alternativo. Revisar que se lean en tema claro y oscuro, en un panel estrecho y desde una importación sin conexión.

### 3. Preparar las presentaciones para clase

- Usar [LaTeX Beamer](https://ctan.org/pkg/beamer) para la primera prueba. Elegir el tema después de proyectar el PDF piloto. Evaluar legibilidad desde el fondo del salón, contraste, código en español y facilidad para que otro docente cambie una diapositiva.
- Empezar con un conjunto por trimestre que agrupe las lecciones, más una introducción breve a cada proyecto. Cada bloque incluye el objetivo, un ejemplo que el docente puede correr en vivo, una predicción para discutir, una actividad guiada y una pregunta de cierre. Añadir notas de clase con tiempos orientativos, errores frecuentes y evidencia que se puede recoger.
- Entregar PDF, fuentes `.tex`, visuales y un procedimiento breve de compilación. Usar los mismos ejemplos y diagramas de la versión del curso. Verificar el PDF en proyección y compilar las fuentes en una copia limpia.

### 4. Preparar el paquete y el repositorio de distribución

El repositorio de trabajo sigue siendo la fuente de los cambios. Para el repositorio público derivado, preparar una copia de los archivos autorizados desde un punto identificado del repositorio de trabajo. Esto permite revisar qué se publica y repetir el proceso sin mantener dos cursos a mano.

| Entregable de una versión | Uso |
| --- | --- |
| ZIP original exportado por JetBrains Academy | Importar con **My Courses → Open Course from Disk**, también para colegios que distribuyan el archivo por su cuenta. |
| ZIP opcional del proyecto Python | Extraer y abrir en PyCharm como carpeta, con `uv`, **Run** y pruebas en la terminal. Se identifica con un nombre que lo distingue del archivo importable de Academy. |
| Paquete docente | Guías de instalación y clase, matriz de MEDUCA, consignas, rúbricas compartibles, plantilla de notas, ejemplos de entregas ficticias y procedimiento de corrección por lote. |
| Presentaciones | PDF por trimestre o por unidad y fuentes LaTeX con sus recursos y atribuciones. |
| Notas de versión | Versión del curso, fecha, cambios, versión de Python y de PyCharm usada en la prueba, ruta de instalación y relación entre los archivos publicados. |

- Aprovechar la [guía de evaluación](EVALUACION_DOCENTE.md), el formato de notas y el [corrector](../herramientas/calificar_lote.py). Preparar una edición pública de la planilla con los criterios que el alumno puede consultar. Distribuir las claves y soluciones de evaluaciones supervisadas por el canal que el docente controle. Revisar también qué soluciones y pruebas quedan accesibles dentro del ZIP de Academy, para decidir qué ejercicios sirven como práctica y cuáles como evaluación.
- Recibir archivos `.py` por el canal que el centro ya use. Validar una entrega correcta, otra parcialmente correcta y otra que requiera revisión. Confirmar que el corrector automático solo aporta los puntos de los criterios que puede comprobar. El docente completa el resto de la rúbrica sobre 1000 y aplica la fórmula y el redondeo de su colegio.
- Antes de crear la publicación pública, revisar archivos, permisos de redistribución, créditos, datos de ejemplo y material reservado. Usar una etiqueta para identificar el conjunto y adjuntar los archivos preparados a la publicación. [Publicaciones de GitHub](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)

### 5. Probar el conjunto y publicar cada actualización

1. Desde la misma revisión, producir el ZIP de Academy, el paquete docente y las presentaciones. Registrar los identificadores de la publicación de GitHub y de la versión de Marketplace cuando estén disponibles.
2. Importar el ZIP con un perfil de estudiante en una carpeta nueva. Verificar el entorno `uv`, ausencia del aviso de instalación observado anteriormente, un cuestionario, una imagen con su crédito y al menos una actividad de salida y una de `unittest` con respuesta incorrecta y correcta. Ejecutar las soluciones de autor y completar una secuencia de proyecto. Repetir el recorrido de instalación en un equipo representativo del colegio.
3. Hacer que un docente siga la guía con datos ficticios. Debe poder abrir una presentación, asignar un ejercicio, recibir el archivo, registrar su rúbrica, producir el CSV del lote y calcular la nota con el sistema de su centro.
4. Publicar los archivos verificados en GitHub y enviar la actualización desde PyCharm con la [guía de Marketplace](../MARKETPLACE.md). Registrar si la versión está enviada, en revisión o disponible. Conservar la versión anterior como descarga para clases que ya la estén usando.

## Cómo retomar con poco tiempo

- **20–30 minutos.** Corregir un grupo pequeño de textos visibles, verificar el resultado en PyCharm y dejar anotado el siguiente archivo.
- **45–75 minutos.** Cerrar un ejemplo con sus pruebas, un recurso visual con su actividad o un bloque de diapositivas con su PDF.
- **Una sesión de laboratorio.** Reservar ese tiempo para la importación limpia y la prueba con la configuración real del colegio.

El volumen principal de trabajo estará en comprobar los ejemplos y preparar presentaciones que funcionen en aula. Las cinco horas iniciales sirven para medir cuánto toma revisar una unidad y producir un bloque de diapositivas reutilizable. Con esos dos tiempos reales se puede estimar el resto por trimestre. La moderación de Marketplace y el acceso al laboratorio avanzan por su propio calendario.

Al cerrar cada sesión, registrar la unidad o entregable, qué se modificó, la prueba realizada y su resultado, el primer paso pendiente y la versión o ruta donde quedó el material.

## Avance del 9 de diciembre de 2026

- La instalación quedó alineada con PyCharm, Python 3.15 y `uv`. Los dos pasos revisados de Inventario pasaron 13 pruebas con soluciones de referencia en una copia de trabajo.
- Se corrigieron los 15 títulos de lección y se hizo la primera pasada en las lecciones 1 a 3. La lección de identificadores distingue palabras reservadas y contextuales. Una solución de referencia pasó las diez pruebas, incluidas `class`, `match` y un nombre con tilde.
- Se incorporaron la línea de tiempo original, el retrato acreditado de Guido y diagramas de asignación, decisiones y retorno. Las figuras tienen versiones para temas claro y oscuro, y preguntas de predicción asociadas.
- La [primera presentación y sus notas de clase](presentaciones/README.md) ya se pueden usar como piloto. El ZIP de revisión visual se verificó como proyecto Python extraído, con los recursos incluidos y las tres pruebas de instalación aprobadas.
- Se prepararon [16 soluciones de autor para las lecciones 1 a 3](soluciones_autor/README.md) y se alineó el nombre de `empieza_con_guion_bajo` entre el enunciado, la plantilla y las pruebas. Con Python 3.15 pasaron las 16 soluciones y fallaron las 16 plantillas iniciales, como corresponde. El ZIP de prueba generado por JetBrains conservó las plantillas de las 16 actividades. PyCharm aprobó las cinco pruebas del primer ejercicio y la ejecución conjunta agotó el tiempo antes de emitir el informe completo.

### Validación de las actividades y del ZIP de laboratorio

- Las **106 actividades de programación** pasaron sus **427 casos** con Python 3.15.2. El archivo de Academy mantiene las 18 unidades, las 184 actividades y las plantillas del alumnado. Las soluciones de los tres retos evaluables quedaron en el parche reservado del docente.
- Se corrigieron los módulos compartidos de los proyectos guiados. En una importación limpia, **Check** aprobó las siete pruebas del paso 4 de Inventario después de resolver las importaciones desde la raíz del curso.
- Tres retos de salida incorporaron una línea `FIN` para trabajar con la entrada que JetBrains Academy deja abierta durante **Check**. Las 22 actividades de salida terminaron con el resultado esperado en una prueba que conserva abierta esa entrada.
- La comprobación completa de JetBrains Academy terminó con el mensaje **All tasks are solved correctly**. Se igualaron también los saltos de línea en cinco archivos de salida, que PyCharm compara carácter por carácter.
- Se comprobó la importación en la interfaz de PyCharm, con respuestas correctas e incorrectas en un ejercicio de salida y otro de `unittest`. El ZIP piloto vigente se puede copiar a la USB para hacer el mismo recorrido en el colegio.

## Avance del 24 de diciembre de 2026

- Se corrigieron los marcadores de once actividades y se regeneraron los seis parches de autor desde el curso vigente. Los 107 archivos con marcadores reconstruyen su plantilla. Pasaron las **106 actividades y los 427 casos** con Python 3.15.3.
- Se corrigieron tres cuestionarios cuyas opciones no incluían la salida del programa, uno con una explicación de otro código y dos con opciones repetidas. La plantilla del historial de Inventario ya pide el mismo texto que comprueba su prueba.
- El corrector se probó con nueve entregas ficticias de tres actividades. Distinguió entregas correctas, parciales, sin archivo, sin dependencias y con un ciclo infinito. La planilla sumó los puntos y señaló filas duplicadas, desconocidas, fuera de rango y sin evidencia.
- La planilla docente quedó sincronizada con los títulos y las claves del curso. La edición pública contiene los criterios y excluye las claves.
- Las tres presentaciones trimestrales compilan y tienen [notas docentes](presentaciones/NOTAS_DOCENTES.md).
- El complemento de JetBrains Academy exportó `ProgramacionII-Academy-2026-12-24.zip` y lo importó en una carpeta vacía con las 184 actividades. El ZIP piloto del 9 de diciembre se conserva.
- Al extraer los paquetes se detectó que la teoría de la lección 3 mostraba una imagen inexistente. Se agregó el diagrama en sus variantes clara y oscura.
- El corrector compara la salida esperada fuera del contenedor, valida el informe de las pruebas y marca como provisional el puntaje de las tareas `unittest`.
- La validación nativa de JetBrains Academy aprobó las 106 actividades de programación. No responde cuestionarios, así que esos quedan para la revisión en la interfaz.
- `herramientas/empaquetar_docente.py` crea el paquete docente público y el reservado.
- Al recorrer ese ZIP en la interfaz se encontraron y corrigieron varios problemas, y se generó `ProgramacionII-Academy-2026-12-24.1.zip`. Los mensajes de error mostraban invertidos el valor esperado y el obtenido en 71 archivos de pruebas. Las soluciones de práctica se podían abrir después de un fallo. Varias opciones de cuestionarios mostraban tildes dañadas.
- El curso importado desactiva el autocompletado con IA de PyCharm. **Get Hint** sigue visible y queda a cargo de la supervisión docente.

Falta probar el ZIP nuevo en un equipo del colegio, hacer público el repositorio de distribución `programacion-ii-curso` y enviar la actualización a Marketplace.
