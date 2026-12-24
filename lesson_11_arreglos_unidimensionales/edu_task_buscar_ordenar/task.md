# Búsqueda y ordenamiento de un vector

Trabaja con una lista de tiempos de una carrera escolar, medidos en segundos.

- `buscar_tiempo(tiempos, objetivo)` recorre la lista de izquierda a derecha
  y devuelve el primer índice igual al objetivo. Devuelve `-1` si el tiempo
  no aparece. Practica un recorrido explícito con `for` y un índice.
- `ordenar_tiempos(tiempos)` devuelve una lista nueva, de menor a mayor,
  conservando los tiempos repetidos. Puedes usar `sorted`.

Para `[18, 15, 18, 16]`, buscar `18` devuelve `0`, buscar `20` devuelve
`-1` y ordenar devuelve `[15, 16, 18, 18]`. La lista original conserva
el orden en que llegaron los datos.

Explica qué información se pierde si ordenas la lista antes de buscar la
primera aparición en el registro original.
