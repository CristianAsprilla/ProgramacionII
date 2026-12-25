# Paso 5: buscar productos

En este paso vas a añadir funciones de **búsqueda** al catálogo.

## Objetivo

### `buscar_producto(catalogo, nombre)`

Busca un producto por nombre exacto. Retorna el precio o `None`.

### `buscar_productos_por_precio(catalogo, precio_max)`

Retorna una lista de nombres cuyo precio es <= `precio_max`.

## Pistas

- `dict.get(clave)` retorna `None` si la clave no existe.
- Para la búsqueda por precio: list comprehension: `[nombre for nombre, precio in catalogo.items() if precio <= precio_max]`.

## ¿Cómo probar?

Haz clic en **Check** y comprueba que pasan las pruebas.
