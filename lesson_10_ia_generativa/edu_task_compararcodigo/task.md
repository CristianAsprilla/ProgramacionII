# Comparar código generado con tu propio criterio

Al comparar dos fragmentos, puedes contar las líneas que contienen código. Dos soluciones de la misma longitud pueden comportarse de forma distinta. Usa las pruebas para comprobar su comportamiento.

Implementa `contar_lineas_codigo(texto)`. Una línea cuenta como código si:

1. Tiene algún carácter distinto de espacios o saltos de línea (no está vacía).
2. **No** comienza con `#` después de eliminar espacios al inicio (no es un comentario).

El texto puede venir como una sola cadena con saltos de línea (`\n`). Divídelo con `texto.splitlines()` y revisa cada línea.