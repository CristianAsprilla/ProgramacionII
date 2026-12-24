# Paso 4: Matriz de ventas y menú final

Ahora vas a integrar una **matriz
de ventas** y el **menú principal** que conecta todas las funciones.

## Estructura de la matriz de ventas

Una **matriz 4x3** (lista de listas) con esta forma:

```
              Prod 0   Prod 1   Prod 2
Trim I          [v,      v,        v]
Trim II         [v,      v,        v]
Trim III        [v,      v,        v]
Total anual     [v,      v,        v]
```

- Las **3 primeras filas** son los trimestres 1, 2 y 3.
- La **cuarta fila** es el total anual (se actualiza automáticamente).
- Las **columnas** son los productos del catálogo.

## Funciones a implementar

### `registrar_venta(ventas, trimestre, producto_idx, cantidad)`

Suma `cantidad` a la celda del producto y trimestre dados, y también a la
celda del total anual. Los dos índices empiezan en 0. El trimestre I es
`0` y el primer producto también es `0`.

```python
>>> ventas = [[0, 0, 0] for _ in range(4)]
>>> registrar_venta(ventas, 0, 0, 5)
>>> ventas[0][0]
5
>>> ventas[3][0]
5
```

### `generar_reporte(ventas, catalogo)`

Devuelve un `str` con el reporte formateado, por ejemplo:

```
Reporte de ventas (unidades)
                Cuaderno   Lapiz   Borrador
Trim I               5         0         0
Trim II              3         0         0
Trim III             2         0         0
Total              10         0         0
```

### `ejecutar_opcion(opcion, catalogo, ventas, historial, pila)` y `main()`

Conecta las funciones en el menú:

| Opción | Acción |
|---|---|
| `"1"` | Pedir nombre, precio, stock; agregar producto; apilar la op. |
| `"2"` | Pedir nombre; buscar y mostrar. |
| `"3"` | Pedir nombre y delta; actualizar stock; apilar la op. |
| `"4"` | Llamar a `deshacer(catalogo, pila)` y mostrar el mensaje si se deshizo una operación. |
| `"5"` | Imprimir el reporte. |
| `"6"` | Devolver `False`. |

Para probar un reporte con ventas registradas, llama primero a
`registrar_venta()` con una matriz de ejemplo y pásala a
`generar_reporte()`. En el menú, la opción 3 ajusta el stock del catálogo.

## Pistas

- Para el `match/case`, fíjate en el patrón del Proyecto II.
- Para `main()`, usa `while True` con un `if not ejecutar_opcion(...): break`.
- Pasa las mismas colecciones a `ejecutar_opcion` en cada vuelta para
  conservar los datos. Devuelve `False` para salir y `True` para continuar,
  incluso si la opción es inválida.

## ¿Cómo probar?

Haz clic en **Check** y comprueba que pasan las siete pruebas.
Ejecuta el ejercicio desde PyCharm y prueba todas las opciones del menú.
