# Préstamo de materiales del laboratorio

El laboratorio lleva un catálogo `disponibles` que asocia cada nombre de
material con una cantidad entera. El `historial` es una lista de tuplas
`(material, cantidad)` que representa los préstamos que se pueden deshacer.

Completa dos funciones:

- `prestar(disponibles, historial, material, cantidad)` descuenta
  `cantidad` del material, agrega la operación al final del historial y
  devuelve `True`. Si el material no existe, la cantidad es cero o
  negativa, o no hay unidades suficientes, devuelve `False` y no modifica
  ninguna colección.
- `deshacer_prestamo(disponibles, historial)` extrae la última
  operación, devuelve sus unidades al catálogo y retorna la tupla
  extraída. Si el historial está vacío, devuelve `None`. Puedes asumir que
  cada operación del historial corresponde a un material del catálogo.

Ejemplo:

```python
disponibles = {"regla": 3, "tijera": 2}
historial = []
prestar(disponibles, historial, "regla", 2)    # True
prestar(disponibles, historial, "tijera", 1)   # True
deshacer_prestamo(disponibles, historial)     # ("tijera", 1)
# disponibles queda {"regla": 1, "tijera": 2}
# historial queda [("regla", 2)]
```

## Evidencias

- Entrega `main.py` y una tabla que muestre el catálogo y la pila después
  de cada operación del ejemplo. Agrega un intento rechazado y compara el
  estado antes y después.
- Ejecuta **Check**. Durante la revisión, predice qué se devuelve al
  deshacer dos préstamos en orden inverso, ejecútalos y explica por qué
  el catálogo y el historial cumplen funciones diferentes.
