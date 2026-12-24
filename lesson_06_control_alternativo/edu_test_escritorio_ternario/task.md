# Ejercicio: prueba de escritorio del operador ternario

En Python, el operador ternario permite elegir entre dos valores según una condición: `valor_true if condicion else valor_false`. En esta actividad vas a implementar esa lógica en una función.

## Objetivo

Implementa `evaluar_ternario(condicion, valor_true, valor_false)` que retorne `valor_true` si la condición es `True`, sino `valor_false`.

## Ejemplos

```python
>>> evaluar_ternario(True, "mayor", "menor")
"mayor"

>>> evaluar_ternario(5 > 3, 1, 0)
1
```

## Pistas

- En Python: `valor_true if condicion else valor_false`.
- En función: `return valor_true if condicion else valor_false`.

## ¿Cómo probar?

Haz clic en **Check** y verifica que las 5 pruebas pasen.
