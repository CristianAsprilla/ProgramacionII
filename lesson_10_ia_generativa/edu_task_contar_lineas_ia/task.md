# Ejercicio: contar líneas de código

La IA generativa produce código que a veces incluye comentarios innecesarios o líneas vacías. En esta actividad vas a implementar una función que cuenta las líneas que tienen código real.

## Objetivo

Implementa `contar_lineas_codigo(codigo)`. Cuenta las líneas que tienen contenido después de quitar los espacios de los extremos y cuyo primer carácter visible es distinto de `#`. Un comentario al final de una línea de código no afecta el conteo.

## Ejemplos

```python
>>> contar_lineas_codigo("x = 1\ny = 2")
2

>>> contar_lineas_codigo("# hola\nx = 1")
1
```

## Pistas

- Divide con `splitlines()`.
- Aplica `.strip()` a cada línea.
- Descarta la línea si queda vacía o comienza con `#`.

## ¿Cómo probar?

Haz clic en **Check** y comprueba que pasan las pruebas.