# Paso 7: guardar y cargar notas

En este paso vas a implementar la **persistencia**: guardar las notas a un archivo y cargarlas de vuelta.

## Objetivo

### `guardar_notas(notas, ruta_archivo)`

Guarda cada nota en una línea del archivo.

### `cargar_notas(ruta_archivo)`

Lee cada línea del archivo y la convierte a float. Si el archivo no existe, retorna lista vacía.

## Pistas

- `open(ruta, "w")` para escribir, `open(ruta, "r")` para leer.
- Para escribir: `archivo.write(f"{nota}\\n")` en un bucle.
- Para leer: `return [float(linea.strip()) for linea in open(ruta)]`.
- Para el caso de archivo inexistente: `try/except FileNotFoundError`.

## ¿Cómo probar?

Haz clic en **Check** y comprueba que pasan las pruebas.
