# Ejercicio: prueba de escritorio de diccionario

En esta actividad vas a simular operaciones de inserción y acceso sobre un diccionario.

## Objetivo

Implementa `simular_diccionario(operaciones)` que reciba una lista de operaciones y retorne los valores obtenidos en cada operación `get`.

## Formato de operaciones

- `"set clave valor"` guarda el valor asociado con la clave. Conserva el valor como texto, incluso si contiene solo cifras.
- `"get clave"` obtiene el valor asociado a la clave.

## Ejemplo

```python
ops = ["set nombre Ana", "set edad 17", "get nombre", "get ciudad"]
# ciudad no existe, asi que retorna None
print(simular_diccionario(ops))  # ["Ana", None]
```

## Pistas

- Separa cada operación con `op.split(maxsplit=2)`.
- Si `parts[0] == "set"`, haz `dict[parts[1]] = parts[2]`.
- Si es "get", agrega `dict.get(parts[1])` a la lista de resultados.
- `.get()` retorna None si la clave no existe (no lanza error).

## ¿Cómo probar?

Haz clic en **Check** y comprueba que pasan las pruebas.
