# Cobertura curricular de Programación II

**Programación de Computadoras · Undécimo grado · Bachillerato en Tecnología Informática**\
**Horas de dedicación indicadas por MEDUCA:** 4.

Esta guía usa el *Programa de Estudio de Programación de Computadoras,
Undécimo Grado* del MEDUCA, páginas impresas 8 a 20. La ficha de datos
generales aporta el nombre de la asignatura, el bachillerato y las horas.
El [plan anual del repositorio](../Plan%20Anual%20-%20Programaci%C3%B3n%20-%2011%20-%202026.docx)
sirve de referencia para la organización en tres trimestres.

## Correspondencia por área

| Área del programa | Contenidos que trabaja el curso | Evidencia de aprendizaje |
|---|---|---|
| 1. Introducción al lenguaje (p. 10) | [Lección 1](../lesson_01_historia_paradigmas/theory_task/task.md): historia, características y paradigmas. [Lección 2](../lesson_02_ambiente_desarrollo/theory_task/task.md): instalación, intérprete, IDE y terminal. | Explicar la influencia de lenguajes y paradigmas en una línea de tiempo colaborativa, y demostrar la configuración en un manual breve. |
| 2. Estructuras básicas (pp. 11–13) | [Lecciones 3](../lesson_03_elementos_basicos/theory_task/task.md), [4](../lesson_04_variables_tipos/theory_task/task.md) y [5](../lesson_05_operadores_entradasalida/theory_task/task.md): estructura de un programa, comentarios, identificadores, palabras reservadas, variables, constantes, tipos, asignación, expresiones, operadores, entrada y salida. | En la [tarjeta de presentación](../course_guided_project_i_basico/theory_task/task.md), identificar entrada, proceso y salida, justificar tipos y depurar una conversión con datos ficticios. |
| 3. Estructuras de control (pp. 14–15) | [Lección 6](../lesson_06_control_alternativo/theory_task/task.md): alternativas simples, dobles y múltiples con `if`, `elif`, `else` y `match/case`. [Lección 7](../lesson_07_control_repetitivo/theory_task/task.md): `for`, `while` y ciclo con condición al final. | Representar una decisión y una repetición en pseudocódigo o diagrama. Trazar límites y errores en la [práctica de poscondición](../lesson_07_control_repetitivo/edu_task_ciclo_poscondicion/task.md) y la [calculadora de notas](../course_guided_project_ii_control/theory_task/task.md). |
| 4. Subprogramas (pp. 16–18) | [Lecciones 8](../lesson_08_funciones/theory_task/task.md) y [9](../lesson_09_subrutinas/theory_task/task.md): funciones y procedimientos, llamadas con y sin parámetros, retornos, paso por valor y referencia como conceptos y comportamiento de los argumentos en Python. [Lección 10](../lesson_10_ia_generativa/theory_task/task.md): generación, comparación, prueba y corrección de código. | Justificar una descomposición en funciones, predecir los efectos en la [práctica de parámetros](../lesson_09_subrutinas/edu_task_parametros_mutables/task.md) y entregar la comparación de dos soluciones con sus casos de prueba. |
| 5. Arreglos y estructuras de datos (pp. 18–20) | [Lecciones 11](../lesson_11_arreglos_unidimensionales/theory_task/task.md) y [12](../lesson_12_arreglos_bidimensionales/theory_task/task.md): representación, inicialización, acceso, lectura, escritura, recorrido, búsqueda y ordenamiento. [Lecciones 13](../lesson_13_listas_dinamicas/theory_task/task.md), [14](../lesson_14_pilas/theory_task/task.md) y [15](../lesson_15_diccionarios/theory_task/task.md): inserción, eliminación, recorrido, LIFO y acceso por clave. | Resolver la [búsqueda y ordenamiento](../lesson_11_arreglos_unidimensionales/edu_task_buscar_ordenar/task.md), calcular los [promedios por fila](../lesson_12_arreglos_bidimensionales/edu_task_notasclase/task.md) y justificar las estructuras del [inventario escolar](../course_guided_project_iii_colecciones/theory_task/task.md). |

En Python se usan listas para representar vectores y listas de listas para
representar matrices. Las prácticas de vectores y matrices mantienen la forma
del conjunto de datos cuando el problema lo pide. La lección de listas dinámicas
trabaja operaciones que cambian su longitud. El bloque de control adapta
`switch` con casos literales de `match/case` y `do-while` con
`while True` y una comprobación de salida al final del cuerpo.

## Actividades de aula

### Primer trimestre

- En equipos, construyan una línea de tiempo con al menos tres lenguajes.
  Para cada uno, documenten un hito, un paradigma y una aplicación. Compartan
  su aporte en un foro breve y expliquen un cambio entre dos hitos.
- En parejas, preparen un manual de una página con pasos para configurar el
  intérprete, comprobar la versión y ejecutar un programa. Intercambien
  los manuales y comprueben si otra pareja puede reproducir el procedimiento.
- En el proyecto de la tarjeta, usen datos inventados. Marquen con colores la
  entrada, el procesamiento y la salida de una parte del programa. Prueben un
  valor válido y uno que requiera corregir una conversión.

### Segundo trimestre

- Antes de programar el menú de la calculadora, dibujen o escriban qué sucede
  al elegir una opción válida, una inválida y la opción de salir. Simulen el
  flujo en una tabla y corrijan un error que cambie la decisión o la repetición.
- En la integración del menú, expliquen qué funciones devuelven datos y qué
  subrutinas producen una salida visible. Alternen los roles de programación
  y revisión. Cada integrante debe poder reproducir una prueba.
- Realicen el laboratorio de IA de la lección 10. Entreguen resultados
  esperados y reales, el defecto detectado, la corrección y la verificación.

### Tercer trimestre

- Modelen datos agregados de una segunda materia, como conteos de reciclaje por
  salón y día, con una matriz. Justifiquen por qué una sola lista no expresa la
  relación fila-columna. Calculen totales y registren una corrección a un dato.
- En el inventario, registren tres operaciones, deshagan la última y expliquen
  con una tabla el estado de la pila. Busquen un producto por clave y expliquen
  cuándo usar el catálogo y cuándo recorrer la lista de operaciones.
- Para cerrar, presenten el problema del entorno que eligieron, el modelo de
  datos y una prueba aportada por cada integrante.

## Criterios de revisión

| Criterio | Evidencia observable |
|---|---|
| Diseño | El estudiante identifica entradas y salidas, traza el algoritmo y justifica la estructura elegida. |
| Implementación | El programa cumple su contrato y resuelve un caso normal y un caso límite relevante. |
| Depuración | El estudiante reproduce un defecto, explica su causa y vuelve a comprobar la corrección. |
| Colaboración y responsabilidad | Cada integrante explica una contribución y una revisión. La entrega identifica el origen de los datos y el uso de asistentes de código cuando corresponda. |

Aplica estos criterios durante la práctica de aula. La [guía de evaluación
docente](EVALUACION_DOCENTE.md) incluye tres retos individuales, una rúbrica
y un procedimiento para recoger y revisar evidencias.
