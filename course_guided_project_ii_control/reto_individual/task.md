# Resumen de una jornada escolar

Completa `resumir_asistencia(asistencias, minimo)`. Recibe una lista con
los conteos diarios de personas (enteros no negativos) y un mínimo
diario (entero no negativo). Devuelve una tupla con dos números:

1. El total de personas registradas en todos los días.
2. La cantidad de días que alcanzan o superan el mínimo.

Recorre la lista con un ciclo y usa una decisión para actualizar el
conteo de días. La función devuelve `(0, 0)` para una lista vacía y
conserva la lista que recibe.

```python
resumir_asistencia([8, 10, 12], 10)  # (30, 2)
resumir_asistencia([0], 0)          # (0, 1)
resumir_asistencia([], 10)           # (0, 0)
```

## Evidencias

- Traza una fila por día para el primer caso, con el conteo diario, el
  total acumulado y la cantidad de días que cumplen.
- Entrega `main.py`. Presenta tu traza y registra una prueba propia en
  la que un día iguale al mínimo. Usa **Check** para los demás casos.
- Durante la revisión explica por qué usaste `>=`. Cambia la condición
  a una comparación estricta cuando el docente lo indique y predice
  qué pasa con un día justo en el mínimo.
