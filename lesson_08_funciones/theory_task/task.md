# Funciones: definición, parámetros y retorno

Una función agrupa una tarea reutilizable. Se define con `def`; sus parámetros reciben datos y `return` entrega un resultado.

```python
def calcular_itbms(precio: float) -> float:
    """Calcula el 7 % de ITBMS de un precio."""
    return precio * 0.07
```

La cadena entre comillas triples es un **docstring**: explica el propósito. Los *type hints* (`float`, `-> float`) documentan tipos y ayudan al IDE, aunque Python no los obliga durante la ejecución.

Los argumentos pueden enviarse por posición (`saludar("Luis", "Buenos días")`) o por nombre (`saludar(saludo="Hola", nombre="Luis")`). Un parámetro puede tener valor predeterminado, pero los parámetros sin valor deben aparecer primero.

Una función `lambda` representa una expresión corta y anónima:

```python
doble = lambda numero: numero * 2
print(doble(5))
```

Prefiere `def` cuando la lógica necesite varias líneas o documentación. Al terminar podrás diseñar funciones claras, invocarlas de distintas formas y devolver resultados.

## Funciones sin parámetros

Una función también puede ejecutar una tarea que no requiere datos de quien
la llama. Declárala con paréntesis vacíos y llámala con `()`. La biblioteca
estándar y las funciones que escribes con `def` pueden combinarse en un
programa principal.

```python
def mostrar_encabezado():
    print("Reporte de la feria escolar")

def calcular_total(cantidad, precio):
    return cantidad * precio

mostrar_encabezado()
print(calcular_total(3, 1.25))
```

Si el programa necesita usar el resultado en otro cálculo, devuélvelo con
`return`. Si la tarea consiste en mostrar un mensaje, como en
`mostrar_encabezado()`, basta con realizar esa acción. Al llegar al final
sin un `return` explícito, Python devuelve `None`.

![mostrar_encabezado() muestra texto en la consola y devuelve None. calcular_total(3, 1.25) devuelve 3.75, un valor que se puede guardar en total.](retorno_funcion.png)

Predice qué ocurre en estas llamadas después de definir las funciones del
ejemplo. ¿Qué valor queda en `encabezado`? ¿Qué valor se puede usar para
calcular el total con un recargo de una unidad?

```python
encabezado = mostrar_encabezado()
total = calcular_total(3, 1.25)
print(total + 1)
```
