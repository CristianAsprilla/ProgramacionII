# Revisar comentarios redundantes

Un comentario aporta valor cuando explica una decisión, una restricción o la
razón de una operación. Algunos comentarios se limitan a narrar el código que
acompañan.

Implementa `tiene_comentarios_redundantes(codigo)`. Devuelve `True` si alguna
línea que comienza con `#` (después de quitar los espacios iniciales) contiene
alguno de estos patrones. La comparación ignora mayúsculas y minúsculas.

- `esta funcion`, `esta clase`, `este metodo`
- `ahora retornamos`, `ahora hacemos`
- `el siguiente codigo`

El ejercicio usa frases sin tildes para practicar búsqueda de texto. Por
ejemplo, `# Ahora retornamos el resultado` coincide con un patrón y
`# Algoritmo de Euclides` no coincide. Revisa el contexto antes de decidir si
un comentario merece editarse. Estas frases pueden aparecer en código escrito
por cualquier persona o herramienta.
