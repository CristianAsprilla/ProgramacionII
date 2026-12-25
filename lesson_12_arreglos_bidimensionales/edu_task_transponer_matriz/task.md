# Ejercicio: transponer una matriz

La transpuesta de una matriz intercambia filas por columnas. En esta actividad vas a implementar esa operación fundamental.

## Objetivo

Implementa `transponer(matriz)` que retorne la matriz transpuesta.

## Ejemplos

```python
>>> transponer([[1, 2, 3], [4, 5, 6]])
[[1, 4], [2, 5], [3, 6]]
```

## Pistas

- Puedes usar `zip(*matriz)` que es la forma más directa.
- O con listas por comprensión: `[[fila[i] for fila in matriz] for i in range(len(matriz[0]))]`.

## ¿Cómo probar?

Haz clic en **Check** y comprueba que pasan las pruebas.