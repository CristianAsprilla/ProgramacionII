# Notas docentes de las presentaciones

Cada lección ocupa una clase de unos 40 minutos y sigue el mismo recorrido.
Ajusta los tiempos a tu grupo.

| Tiempo | Momento | Qué hacer |
| --- | --- | --- |
| 5 min | Objetivo | Lee el objetivo y pide un ejemplo de la clase anterior. |
| 10 min | Diagrama o tabla | Deja que el grupo lea la figura antes de explicarla. |
| 10 min | Predicción y ejecución | Recoge predicciones por escrito. Después ejecuta el archivo de `ejemplos/`. |
| 10 min | Actividad de aula | Trabajo en parejas con el archivo abierto en PyCharm. |
| 5 min | Cierre individual | Recoge la respuesta en papel o en el canal de entrega. |

Las respuestas de abajo salen de ejecutar los ejemplos con Python 3.15.

## Trimestre I

| Lección | Resultado de la demostración | Error frecuente | Evidencia |
| --- | --- | --- | --- |
| 1. Historia y paradigmas | `total` pasa por 3, 5 y 10. Con `[4, 0, 2]` pasa por 4, 4 y 6. | Creer que el cero salta la vuelta. | Traza de las tres vueltas. |
| 2. Ambiente | `Hola, mundo` en una línea. Repetir la instrucción produce dos líneas. | Ejecutar desde otra carpeta. Hay que comprobar la carpeta actual y el nombre del archivo. | Pasos escritos que otra pareja pudo seguir. |
| 3. Elementos básicos | `iskeyword` es verdadero para `class` e `issoftkeyword` para `match`. `isidentifier` es verdadero para los tres. | Pensar que `isidentifier` descarta las palabras reservadas. `2total` y `nota final` son inválidos. | Un nombre mejorado y un comentario con la unidad. |
| 4. Variables | `17 12` e `int`. Con `12.5` se obtiene `17.5 12.5` y `float`. | Suponer que `copia` cambia con `saldo`. Con `"12"`, `saldo += 5` produce `TypeError`. | Tabla de valores línea por línea. |
| 5. Entrada y salida | `Area: 10.00 m2`. Con altura cero, `0.00`. El perímetro es 13.0 y sin paréntesis da 9.0. | Escribir `2,5`. `float()` produce `ValueError` con la coma decimal. | Tipo antes y después de convertir. |
| Proyecto I | La segunda línea indica 17 años. | Guardar la edad como `"16"`. La suma con 1 produce `TypeError`. | Flujo de un dato desde la entrada hasta la tarjeta. |

## Trimestre II

| Lección | Resultado de la demostración | Error frecuente | Evidencia |
| --- | --- | --- | --- |
| 6. Alternativas | `Alcanza el mínimo`. Con `>` se imprime `Queda por debajo`. | Probar solo valores lejanos del límite. | Resultado con 2.9, 3.0 y 3.1. |
| 7. Repetitivas | Tres lecturas con `N`, `N`, `S`. Una lectura si la primera respuesta es `S`. | Esperar que `range(1, 4)` incluya el 4. Al omitir la estación 2 quedan 1 y 3. | Traza de las dos secuencias. |
| 8. Funciones | Se imprime el encabezado y después `None 4.75`. | Confundir lo que se imprime con lo que se devuelve. | Resultado guardado y reutilizado. |
| 9. Subrutinas | `3 4` y `['Ana', 'Luis']`. | Creer que reasignar un parámetro cambia la variable de quien llama. | Dibujo con los nombres que comparten la lista. |
| 10. IA generativa | `3.0` y el mensaje de división entre cero. El contrato pide `None` para la lista vacía. | Aceptar el código porque el primer caso funciona. | Tabla de esperado y observado, antes y después de corregir. |
| Proyecto II | `90.0`. Sin notas, `None`. | Conectar el menú antes de probar las funciones. | Diagrama con una opción válida, una inválida y la salida. |

## Trimestre III

| Lección | Resultado de la demostración | Error frecuente | Evidencia |
| --- | --- | --- | --- |
| 11. Vectores | `[18, 20, 22, 25]` y `True`. El 25 queda en el índice 3. | Usar la cantidad de elementos como último índice. En la búsqueda, 22 está en el índice 2 tras tres comparaciones. | Índice y número de comparaciones, con un dato presente y otro ausente. |
| 12. Matrices | `4.0`, `13.3`, `12.8` y `14.6`. Cambia la celda `[1][2]`. El valor 5.0 está en `[2][0]`. | Invertir fila y columna. | Suma de la primera columna original, 13.4. |
| 13. Listas dinámicas | `pan` y `['arroz', 'leche']`. | Esperar un valor de `remove`, que devuelve `None`. `pop(0)` devuelve `arroz` y deja `['leche', 'pan']`. | Lista y valor devuelto después de cada llamada. |
| 14. Pilas | `segundo`, `segundo`, `primero` y `True`. | Usar `pop()` para consultar la cima. Con la pila vacía, `pop()` produce `IndexError`. | Estado de la pila después de dos acciones deshechas. |
| 15. Diccionarios | `11`, `Sin registro` y `False`. `get` no agrega la clave. | Consultar con corchetes una clave que puede faltar. | Consulta de un producto inexistente sin detener el programa. |
| Proyecto III | `20`. Con `"Regla"` se imprime `Sin registro`. | Guardar en la pila solo el nombre. Hace falta la cantidad para revertir. | Tabla con catálogo, historial y pila en cada paso. El catálogo pasa de 20 a 17 y vuelve a 20. |

## Cierre de trimestre

La última diapositiva presenta el reto individual y la rúbrica sobre 1000
puntos. Consulta la [guía de evaluación](../EVALUACION_DOCENTE.md) para
preparar la sesión supervisada.
