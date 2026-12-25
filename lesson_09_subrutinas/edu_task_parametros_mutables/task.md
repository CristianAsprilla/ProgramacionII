# Parámetros y cambios en el objeto

Completa dos subprogramas que reciben una lista de asistencia y un nombre.

- `agregar_en_sitio(asistencia, nombre)` añade el nombre a la lista recibida
  y devuelve `None`.
- `crear_lista_ampliada(asistencia, nombre)` devuelve una lista nueva con los
  nombres originales seguidos del nombre recibido. La lista recibida conserva
  su contenido.

Usa `append` para mutar la lista. Para crear otra, puedes copiar la lista
antes de usar `append` o concatenar con `[nombre]`. Comprueba qué ve el
programa principal después de cada llamada.

Antes de pulsar **Check**, predice qué se imprime en este ejemplo y explica
por qué la asignación dentro de la función tiene ese efecto.

```python
def reasignar(asistencia):
    asistencia = ["Luis"]

lista = ["Ana"]
reasignar(lista)
print(lista)
```
