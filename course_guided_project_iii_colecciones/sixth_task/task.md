# Paso 6: ordenar el catálogo

En este paso vas a implementar funciones para **ordenar** el catálogo por precio y encontrar el más caro/barato.

## Objetivo

### `ordenar_por_precio(catalogo, descendente=False)`

Retorna una lista de tuplas `(nombre, precio)` ordenada por precio.

### `producto_mas_caro(catalogo)` y `producto_mas_barato(catalogo)`

Retornan el nombre del producto más caro / más barato, o `None` si el catálogo está vacío.

## Pistas

- `sorted(catalogo.items(), key=lambda item: item[1], reverse=descendente)`.
- `max(catalogo, key=catalogo.get)` retorna la clave con el valor máximo.
- `min(catalogo, key=catalogo.get)` retorna la clave con el valor mínimo.

## ¿Cómo probar?

Haz clic en **Check** y comprueba que pasan las pruebas.
