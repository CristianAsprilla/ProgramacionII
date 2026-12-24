# Ejercicio: extraer extensión de archivo

En esta actividad vas a implementar una función útil para el manejo de archivos, una habilidad práctica para cualquier programa.

## Objetivo

Implementa `extension(nombre_archivo)` que reciba el nombre de un archivo (como cadena de texto) y retorne la extensión sin el punto.

## Ejemplos

```python
>>> extension("documento.pdf")
"pdf"

>>> extension("README")
""

>>> extension("datos.csv")
"csv"
```

## Pistas

- Busca el **último** punto en la cadena de texto con `rfind('.')`.
- Si no hay punto, retorna `""`.
- Si el punto esta al final (ej: `"archivo."`), no hay extensión → retorna `""`.
- Para extraer: `nombre_archivo[indice_punto + 1:]`.

## ¿Cómo probar?

Haz clic en **Check** y verifica que las 7 pruebas pasen.
