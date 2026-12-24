# Ejercicio: filtrar números pares

## Objetivo

Implementa `filtrar_pares(lista)` que retorne una **nueva** lista solo con los números pares.

## Ejemplos

```python
>>> filtrar_pares([1, 2, 3, 4, 5, 6])
[2, 4, 6]

>>> filtrar_pares([1, 3, 5])
[]
```

## Pistas

- Un número es par si `n % 2 == 0`.
- Puedes usar lista por comprensión: `[x for x in lista if x % 2 == 0]`.
- O con un bucle `for` y `append`.

## ¿Cómo probar?

Haz clic en **Check** y comprueba que pasan las pruebas.