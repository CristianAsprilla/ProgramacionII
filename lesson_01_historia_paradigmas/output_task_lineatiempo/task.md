# Reto: ordenar la línea de tiempo de los lenguajes

En esta actividad vas a leer varios años desde la entrada estándar (uno por línea, hasta leer la palabra FIN) y los vas a ordenar de menor a mayor.

Antes de programar, elige un hito de la línea de tiempo de la lección y explica con tus palabras qué problema motivó ese trabajo.

## Objetivo

Tu programa debe:

1. Leer líneas desde entrada estándar hasta encontrar "FIN".
2. Convertir cada línea a entero (representa un año).
3. Ordenarlos de menor a mayor.
4. Imprimir los años separados por coma y espacio.

## Ejemplo

Si la entrada es:

```
1991
1972
1958
FIN
```

La salida debe ser:

```
1958, 1972, 1991
```

## Pistas

- Puedes usar `int(linea.strip())` para convertir cada año a entero.
- Puedes usar una lista para ir guardando los años.
- Cuando leas la palabra "FIN" (case-sensitive), terminas la lectura.
- Para ordenar: `lista.sort()` o `sorted(lista)`.
- Para imprimir: `", ".join(str(x) for x in lista)`.

## ¿Cómo probar?

Haz clic en **Check** y el plugin compara tu salida con el archivo `tests/output.txt`.
