# Ejercicio: precedencia de operadores

En Python (y en matemáticas), la multiplicación se evalúa **antes** que la suma. En esta actividad vas a implementar una función que respeta este orden.

## Objetivo

Implementa `calcular_expresion(a, b, c)` que retorne el resultado de `a + b * c` respetando la precedencia.

## Ejemplos

```python
>>> calcular_expresion(1, 2, 3)   # 1 + 2*3 = 1 + 6 = 7
7

>>> calcular_expresion(5, 1, 4)   # 5 + 1*4 = 5 + 4 = 9
9
```

## Pistas

- En Python, `1 + 2 * 3` devuelve `7` (no `9`).
- Si quieres que se evalúe de izquierda a derecha, usa paréntesis: `(1 + 2) * 3` = `9`.

## ¿Cómo probar?

Haz clic en **Check** y verifica que las 5 pruebas pasen.
