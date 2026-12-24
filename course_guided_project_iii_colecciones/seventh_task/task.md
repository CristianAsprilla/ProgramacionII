# Paso 7: estadísticas del catálogo

En este paso vas a implementar funciones de **estadísticas** sobre el catálogo.

## Objetivo

### `valor_total_catalogo(catalogo)`

Suma de todos los precios. `0` si está vacío.

### `precio_promedio(catalogo)`

Promedio de precios. `0` si está vacío.

### `cantidad_productos(catalogo)`

Cantidad de productos (len del diccionario).

### `resumen_catalogo(catalogo)`

Retorna un dict con:
- `cantidad`: int
- `valor_total`: float
- `precio_promedio`: float
- `mas_caro`: nombre (str) del más caro
- `mas_barato`: nombre (str) del más barato

## Pistas

- `sum(catalogo.values())` para valor total.
- Para el promedio: cuida el caso vacío.
- Para los extremos: `max(catalogo, key=catalogo.get)` y `min(catalogo, key=catalogo.get)`.

## ¿Cómo probar?

Haz clic en **Check** y comprueba que pasan las pruebas.
