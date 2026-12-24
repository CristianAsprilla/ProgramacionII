# Ejercicio: categorizar lenguajes por época

En esta actividad vas a clasificar lenguajes de programación según su año de creación, una habilidad útil para entender la evolución del software.

## Objetivo

Implementa la función `categoria_por_ano(ano)` que retorna una cadena de texto según estas reglas:

| Rango | Categoría |
|-------|-----------|
| Antes de 1990 | "antiguo" |
| 1990 a 2010 (inclusive) | "moderno" |
| Después de 2010 | "reciente" |

## Ejemplos

```python
>>> categoria_por_ano(1972)  # C
"antiguo"

>>> categoria_por_ano(1995)  # Java
"moderno"

>>> categoria_por_ano(2020)  # reciente
"reciente"
```

## Pistas

- Usa `if`, `elif` y `else` para evaluar los rangos.
- 1990 y 2010 son **inclusivos** en el rango "moderno".
- Compara con `<` y `>=`.

## ¿Cómo probar?

Haz clic en **Check** y verifica que las 5 pruebas pasen.
