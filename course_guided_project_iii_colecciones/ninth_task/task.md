# Paso 9: reporte de ventas por mes

En este paso vas a implementar funciones de **reporte** sobre la matriz de ventas.

## Objetivo

### `ventas_por_mes(matriz_ventas)`

Retorna una lista con el total de ventas de cada mes (suma de cada columna).

### `mejor_dia(matriz_ventas)`

Retorna el índice (0-based) del día con mayores ventas, o -1 si está vacía.

### `promedio_diario(matriz_ventas)`

Devuelve el promedio de los promedios diarios. Primero divide el total de
cada fila entre la cantidad de columnas. Luego promedia esos resultados.
Si la matriz está vacía, devuelve `0.0`.

Con `[[10, 20], [30, 40]]`, los dos promedios son 15 y 35. El resultado
es 25.0.

## Pistas

- Para `ventas_por_mes`: itera columnas, suma cada columna.
- Para `mejor_dia`: usa `max(range(len(matriz)), key=lambda i: sum(matriz[i]))`.
- Para `promedio_diario`, usa `sum(fila) / len(fila)` para cada día.

## ¿Cómo probar?

Haz clic en **Check** y comprueba que pasan las pruebas.
