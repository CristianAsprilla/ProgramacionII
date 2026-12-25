# Ejercicio: lista de primos hasta N

## Objetivo

Implementa `primos_hasta(n)` que retorne una lista con todos los primos menores o iguales a `n`.

## Ejemplos

```python
>>> primos_hasta(10)
[2, 3, 5, 7]

>>> primos_hasta(20)
[2, 3, 5, 7, 11, 13, 17, 19]
```

## Pistas

- Recorre los enteros desde `2` hasta `n`, inclusive. Si `n < 2`, devuelve una lista vacía.
- Si el número es primo, agrégalo a la lista.
- Puedes reutilizar `es_primo()` si lo importas.

## ¿Cómo probar?

Haz clic en **Check** y comprueba que pasan las pruebas.