# Práctica: frecuencia de palabras

Completa `frecuencia_palabras(texto)`. Separa el texto con `texto.split()` y devuelve
un diccionario que asocie cada palabra con su número de apariciones. Conserva la
ortografía de cada palabra, incluidas las mayúsculas y la puntuación. Si el texto
está vacío o contiene solo espacios, devuelve `{}`.

Por ejemplo, `frecuencia_palabras("hola mundo hola")` devuelve
`{"hola": 2, "mundo": 1}`. Para contar una palabra que aparece por primera vez,
puedes usar `conteo.get(palabra, 0)` como valor inicial.
