# Ejercicio: contar comentarios en código

En esta actividad vas a usar `str.splitlines()` para iterar por las líneas de un código y contar las que son comentarios.

## Objetivo

Implementa `contar_comentarios(codigo)` que reciba un código fuente multilínea y cuente las líneas que empiezan con `#`.

## Ejemplos

```python
>>> contar_comentarios("# hola\nx = 5\n# mundo")
2

>>> contar_comentarios("x = 1\ny = 2")
0
```

## Pistas

- Divide el código en líneas con `codigo.splitlines()`.
- Para cada línea, verifica si `linea.startswith("#")`.
- También considera líneas que son solo espacios (no cuentan como comentario).

## ¿Cómo probar?

Haz clic en **Check** y verifica que las 5 pruebas pasen.
