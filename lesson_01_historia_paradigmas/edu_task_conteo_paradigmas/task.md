# Ejercicio: contar paradigmas

En esta actividad vas a usar un diccionario para agrupar y contar lenguajes según su paradigma. Puedes pensar en un diccionario como una tabla que asocia una clave, el nombre del paradigma, con un valor, la cantidad de lenguajes. Verás esta estructura con más detalle en la lección 15.

## Objetivo

Implementa `contar_paradigmas(lenguajes)` que reciba una lista de tuplas `(nombre, paradigma)` y retorne un diccionario con el conteo por paradigma.

## Ejemplo

```python
>>> datos = [
...     ("Python", "multi-paradigma"),
...     ("C", "imperativo"),
...     ("Haskell", "funcional"),
... ]
>>> contar_paradigmas(datos)
{"multi-paradigma": 1, "imperativo": 1, "funcional": 1}
```

## Pistas

- Recorre la lista con `for`.
- Si el paradigma ya está en el diccionario, incrementa su contador. Si aparece por primera vez, inicia el contador en 1.
- Puedes usar `dict.get(clave, 0)` para inicializar.

## ¿Cómo probar?

Haz clic en **Check** y verifica que las 5 pruebas pasen.
