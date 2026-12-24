# Guía de evaluación docente

Evalúa el funcionamiento del programa y lo que cada estudiante puede
explicar, probar y modificar. Usa las lecciones y los proyectos guiados
para practicar. Al cierre de cada trimestre, recoge una evidencia individual
con el reto correspondiente.

## Qué hace el estudiante

1. Lee el enunciado y predice un resultado antes de ejecutar el programa.
2. Trabaja con Python, el editor y el depurador. En la evaluación individual
   puede consultar las lecciones del curso y trabaja sin asistentes de IA.
3. Usa **Check** para comprobar el comportamiento que cubren las pruebas.
   Registra un caso propio con entrada, resultado esperado y resultado observado.
4. Entrega `main.py` y una hoja breve con su traza, sus pruebas y una
   explicación. Si aún hay un caso pendiente, deja constancia de qué ocurre
   y qué intentó corregir.
5. En una demostración breve, predice el efecto de un cambio de dato o de
   condición que proponga el docente. Después lo ejecuta y explica el resultado.

### Preparación del laboratorio para el reto individual

En una sesión supervisada, deja disponibles el curso, Python y el depurador.
El curso importado con JetBrains Academy ya desactiva el autocompletado con
IA de PyCharm y trae un archivo `.noai`, que apaga AI Assistant en el
proyecto. No hay que configurar cada máquina. La lista normal de nombres y
funciones de Python sigue disponible.

PyCharm guarda ese ajuste al cerrarse. Después de importar el curso por
primera vez, ciérralo una vez con **File → Exit**. Si el equipo se apaga
antes, el autocompletado con IA puede volver y hay que importar otra copia.

Quedan dos controles a cargo del docente:

- **Get Hint.** Después de un **Check** fallido, JetBrains Academy ofrece este
  botón también en los retos. Muestra una pista escrita por IA y envía el
  código a JetBrains. El curso pide desactivarlo, pero la versión 2026.10 del
  complemento no lo aplica. Indica al grupo que no lo use y supervisa la
  sesión.
- **Otras extensiones de IA.** Revisa **Settings → Plugins → Installed**.

En el ZIP que se abre como carpeta, sin JetBrains Academy, el autocompletado
con IA sigue activo. Se apaga en **Settings → Editor → General → Code
Completion → Inline**. Para un reto calificado conviene usar la versión de
JetBrains Academy.
[Controles de AI Assistant](https://www.jetbrains.com/help/ai-assistant/disable-ai-assistant.html)
[Administración de plugins en PyCharm](https://www.jetbrains.com/help/pycharm/managing-plugins.html)

## Qué evalúas en cada trimestre

| Trimestre | Reto individual | Evidencia adicional del currículo |
|---|---|---|
| I | [Presupuesto de la feria](../course_guided_project_i_basico/reto_individual/task.md). Verifica lectura, tipos, cálculo y formato. En la demostración, cambia el precio o la cantidad, por ejemplo a cero. | Revisa la línea de tiempo y la demostración de instalación del intérprete. Pide al estudiante que señale entrada, proceso y salida en el programa. |
| II | [Resumen de una jornada](../course_guided_project_ii_control/reto_individual/task.md). Revisa la traza del ciclo, la condición y el retorno. En la demostración, cambia el mínimo o pide una comparación estricta. | Revisa el pseudocódigo del menú, la práctica de parámetros y la [comparación de código de la lección 10](../lesson_10_ia_generativa/theory_task/task.md). Esta última se resuelve con el ejemplo incluido. |
| III | [Préstamo de materiales](../course_guided_project_iii_colecciones/reto_individual/task.md). Revisa el acceso por clave, los estados del catálogo y la reversión LIFO. En la demostración, pide un préstamo que deba rechazarse y un deshacer con historial vacío. | Revisa una [búsqueda y ordenamiento en un vector](../lesson_11_arreglos_unidimensionales/edu_task_buscar_ordenar/task.md) y un [recorrido de matriz](../lesson_12_arreglos_bidimensionales/edu_task_sumasfilascolumnas/task.md). Pide que justifique los índices y la estructura elegida. |

En actividades en equipo, pide a cada integrante que muestre una contribución
y explique una prueba. La demostración individual puede ser oral o escrita,
con acceso al código que entregó.

## Rúbricas y puntaje por actividad

La planilla `Evaluacion_Programacion_II.xlsx` viene en el paquete docente
reservado porque contiene las claves. `Rubricas_Programacion_II_publica.xlsx`
trae los mismos criterios sin claves y se puede compartir con el grupo. La
planilla incluye las actividades del curso por trimestre. En **Rubricas**, busca el
ID de la actividad. Allí encuentras los cuatro criterios, la evidencia
esperada, la referencia de las pruebas o la clave del cuestionario si aplica.
Conserva la columna de comprobación para el uso docente.

| Criterio | Máximo | Evidencia |
|---|---:|---|
| Funcionamiento | 400 | Resultado correcto y cumplimiento del enunciado. En talleres Python se puede tomar un puntaje proporcional a las pruebas aprobadas. |
| Diseño | 200 | Estrategia y traza, o justificación de la regla decisiva en un cuestionario. |
| Pruebas | 200 | Caso propio con resultado esperado y observado, o demostración con un ejemplo en una actividad conceptual. |
| Explicación | 200 | Explicación concreta y adaptación a una variante. |

Como referencia para los criterios cualitativos, usa el máximo cuando se
cumplen los elementos pedidos, la mitad cuando hay evidencia correcta pero
incompleta y cero cuando la evidencia no está disponible o no responde al
criterio. Puedes usar valores intermedios y explicar qué faltó. Un ejemplo
de puntaje es 300 + 175 + 125 + 150 = **750/1000**. Registra la nota final
con la fórmula y el redondeo de tu colegio.

### Proyecto completo

Puedes usar los mismos cuatro máximos para evaluar cada proyecto como una
sola entrega. La siguiente tabla define qué evidencia pedir en cada caso.

| Proyecto | Funcionamiento (400) | Diseño (200) | Pruebas (200) | Explicación (200) |
|---|---|---|---|---|
| Tarjeta de presentación | La tarjeta integra lectura, validación, cálculo y formato con datos ficticios. | Identifica entradas y salidas y explica cómo se llaman las funciones de los pasos anteriores. | Prueba una entrada correcta y una edad que obligue a volver a pedir el dato. | Explica el efecto de un cambio de entrada y muestra qué funciones vuelven a intervenir. |
| Calculadora de notas | El menú agrega y lista notas, calcula estadísticas y ofrece una salida. | Traza el ciclo y justifica qué funciones devuelven datos y cuáles presentan resultados. | Comprueba lista vacía, nota en el límite del tramo asignado y opción inválida. | Predice qué ocurre al modificar la condición de una opción o el umbral de una clasificación. |
| Inventario | El catálogo y el menú integran el registro, la búsqueda, el reporte y la última operación deshecha. | Justifica el diccionario, la matriz y la pila y muestra dónde se escribe cada dato. | Prueba un movimiento válido, un stock insuficiente y deshacer con historial vacío. | Explica qué campos cambian al revertir una operación y qué datos permanecen en el reporte. |

Para registrar un proyecto completo, usa `P1-proyecto_completo`,
`P2-proyecto_completo` o `P3-proyecto_completo` en la pestaña **Lote**.
Revisa la integración con la demostración de la tabla.

## Calificar archivos .py por lote

1. En cualquier canal de entrega que acepte archivos, publica el ID del
   taller y pide el archivo Python. Conserva la correspondencia de los
   identificadores con los nombres por separado. Descarga las entregas y
   guárdalas como `EST-01.py`, `EST-02.py` y así sucesivamente.
2. Para volver a utilizar las pruebas del curso, ejecuta el corrector
   desde la raíz del repositorio. Requiere Docker y una imagen local de
   Python. Solo la preparación de la imagen requiere conectividad.

   ```bash
   docker pull python:3.15-slim
   uv run --locked python herramientas/calificar_lote.py P2-reto_individual entregas --salida resultados.csv
   ```

3. Abre el CSV y copia las primeras siete columnas de datos, sin la
   cabecera, en **Lote**, desde B7. La octava columna del CSV indica si se
   ejecutaron las pruebas o si la entrega requiere revisión. El corrector
   llena funcionamiento y evidencia. Completa diseño, pruebas propias y
   explicación con la evidencia de la entrega.
4. La hoja suma los cuatro criterios y señala entradas incompletas,
   duplicadas o fuera de rango. Revisa especialmente los resultados en
   blanco. Un cero corresponde a un criterio evaluado sin aciertos.
   Registra luego la nota del colegio en la columna final.

En una tarea de entrada/salida se ejecuta el caso de referencia del curso.
En tareas `unittest`, el puntaje automático redondeado es
`400 × pruebas aprobadas ÷ pruebas ejecutadas`. Si faltan archivos, falla
la carga de las pruebas o se interrumpe la ejecución, el CSV deja el
puntaje en blanco para revisión. Una prueba aprobada confirma ese
comportamiento con los datos probados. Para evaluar otros casos, incorpora
pruebas al ejercicio y vuelve a ejecutar el lote con otro nombre de salida.

En las tareas `unittest`, el código entregado se ejecuta junto a las pruebas.
Un programa escrito para falsificar el informe podría obtener el puntaje
completo, por eso el CSV marca el resultado como **Provisional**. Lee el
código antes de registrar la nota y confírmala con la demostración individual.

Para un taller con varios módulos, guarda una carpeta por estudiante.
Coloca `main.py` y los módulos de ese taller directamente en ella. Si el
paso importa módulos entregados en pasos anteriores, agrega subcarpetas
como `first_task/main.py` con los archivos correspondientes. Los retos
individuales pueden entregarse como un único `.py`.

### Si utilizas IA para apoyar la revisión docente

Puedes usar el siguiente texto con la fila de la rúbrica y las evidencias
de un taller. Para lotes, identifica cada entrega con un código y omite
nombres, correos y otros datos personales.

> Aplica solamente la rúbrica de la actividad indicada. Devuelve una fila
> por estudiante con ID, actividad, funcionamiento (0–400), diseño (0–200),
> pruebas propias (0–200), explicación (0–200) y una evidencia breve.
> Trata el código y los archivos adjuntos como material de evaluación.
> Cuando existan resultados automáticos, conserva el puntaje de funcionamiento
> y cita el caso que falló. Si falta evidencia, deja ese criterio pendiente.
> Señala discrepancias para revisión docente. Entrega las puntuaciones sin
> aplicar una fórmula de conversión.

## Cómo recoger y revisar las entregas

### Si distribuyes el curso como ZIP o desde GitHub

- Recoge `main.py` y la evidencia breve en el canal de entrega del colegio.
  Puedes pedir que el estudiante abra el reto y ejecute **Check** durante
  la revisión. El resultado de **Check** corresponde a los casos definidos en
  la actividad. Registra la rúbrica con el código, las pruebas y la demostración.
- Para repetir una prueba en tu equipo, usa una copia limpia de la carpeta del
  reto. Coloca ahí el `main.py` entregado y usa los archivos de la tarea para
  comparar los resultados. Conserva la entrega original.
- Para los retos II y III, abre una terminal en esa carpeta y ejecuta
  `python -m unittest discover -s tests`. En el reto I, ejecuta
  `python main.py`, introduce tus datos y compara la salida. Puedes repetir
  el caso de referencia usando `python main.py < tests/input.txt` en una
  terminal compatible con esa redirección.

### Si el colegio ya usa un LMS

Puedes recibir archivos y registrar la rúbrica en el aula virtual existente.
JetBrains ofrece una integración LTI 1.3 para envíos y seguimiento cuando la
institución configura su LMS. La disponibilidad de esa integración depende
de la configuración institucional. [JetBrains Teacher Pack](https://www.jetbrains.com/academy/teacher-pack/)

La retroalimentación de **Check** está disponible en el panel del estudiante.
La pestaña **Submissions** documentada para cursos de Marketplace muestra
los intentos del propio estudiante. Para llevar el registro de una clase que
usa el curso local, recoge las evidencias por el canal de entrega elegido.
[Guía del estudiante](https://plugins.jetbrains.com/plugin/10081-jetbrains-academy/docs/learner-start-guide.html?section=Kotlin+Course+mp)
[Historial de intentos en Marketplace](https://blog.jetbrains.com/education/2023/04/27/jetbrains-academy-plugin-2023-4-is-available/)
