# Ejercicio: verificar si un número es primo

En esta actividad vas a implementar la verificación clásica de números primos, una habilidad fundamental en algoritmos.

## Objetivo

Implementa `es_primo(n)` que retorne `True` si `n` es primo, `False` en caso contrario.

## Reglas

- 0 y 1 NO son primos.
- 2 es primo.
- Un número es primo si solo es divisible por 1 y por sí mismo.

## Ejemplos

```python
>>> es_primo(7)
True

>>> es_primo(10)
False   # 10 = 2 * 5

>>> es_primo(2)
True
```

## Pistas

- Casos base: n < 2 retorna False, n == 2 retorna True.
- Para `n > 2`, prueba los divisores desde `2` hasta `math.isqrt(n)`, inclusive.
- Si `n % i == 0` para algún divisor `i`, devuelve `False`. Si ninguno divide a `n`, devuelve `True`.

## ¿Cómo probar?

Haz clic en **Check** y comprueba que pasan las pruebas.