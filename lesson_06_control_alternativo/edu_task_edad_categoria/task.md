# Ejercicio: clasificar edad en categoría

Una operación común en programas es clasificar valores en rangos. En esta actividad vas a implementar una función que clasifica edades en categorías.

## Objetivo

Implementa `clasificar_edad(edad)` que retorne:

| Edad | Categoría |
|------|-----------|
| 0-12 (inclusive) | "nino" |
| 13-17 (inclusive) | "adolescente" |
| 18-64 (inclusive) | "adulto" |
| 65 o más | "adulto mayor" |

## Ejemplos

```python
>>> clasificar_edad(8)
"nino"

>>> clasificar_edad(15)
"adolescente"

>>> clasificar_edad(30)
"adulto"

>>> clasificar_edad(70)
"adulto mayor"
```

## Pistas

- Usa `if`, `elif` y `else`.
- Los límites son **inclusivos**: 12 es "nino", 13 es "adolescente".

## ¿Cómo probar?

Haz clic en **Check** y verifica que las 5 pruebas pasen.
