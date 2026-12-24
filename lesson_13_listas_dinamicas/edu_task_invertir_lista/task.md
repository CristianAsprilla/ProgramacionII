# Ejercicio: invertir una lista sin reverse()

En esta actividad vas a invertir una lista **sin usar** los métodos incorporadas `reverse()` ni `reversed()`. El objetivo es que implementes la lógica manualmente.

## Objetivo

Implementa `invertir_lista(lista)` que retorne una **nueva** lista invertida, sin modificar la original.

## Ejemplos

```python
>>> invertir_lista([1, 2, 3, 4])
[4, 3, 2, 1]

>>> invertir_lista(["a", "b", "c"])
["c", "b", "a"]
```

## Pistas

- Puedes usar slicing: `lista[::-1]` (la forma más directa).
- O con bucle: crear una lista nueva, recorrer la original en reverso, agregar cada elemento.
- O recursivo.

## ¿Cómo probar?

Haz clic en **Check** y verifica que pasen las seis pruebas (incluyendo uno que verifica que NO uses `reverse()`).