# Paso 6: clasificar el desempeño

En esta práctica vas a clasificar promedios en una escala de 1.0 a 5.0.
Los ejemplos de esta actividad ya vienen en esa escala. Los pasos
anteriores usan notas de 0 a 100 para practicar el registro. Usa la
fórmula de tu colegio si necesitas convertir una calificación real.

## Objetivo

### `clasificar_desempeno(promedio)`

| Promedio | Clasificación |
|---|---|
| >= 4.5 | "Excelente" |
| >= 4.0 | "Muy bueno" |
| >= 3.5 | "Bueno" |
| >= 3.0 | "Suficiente" |
| < 3.0 | "Insuficiente" |

### `resumen_desempeno(notas)`

Retorna un diccionario con:

| Clave | Valor |
|---|---|
| `promedio` | promedio de las notas (float) |
| `max` | nota máxima |
| `min` | nota mínima |
| `clasificacion` | resultado de `clasificar_desempeno` |
| `aprobado` | True si promedio >= 3.0, False si no |

Si no hay notas, devuelve `None` para el promedio, el máximo y el mínimo.
Usa `"Sin notas"` como clasificación y `False` en `aprobado`.

## Pistas

- Para `clasificar_desempeno`: usa `if/elif/else` en orden de mayor a menor.
- Para `resumen_desempeno`: reutiliza `calcular_promedio`, o recalcula aquí con `sum(notas)/len(notas)`.

## ¿Cómo probar?

Haz clic en **Check** y comprueba que pasan las pruebas.
