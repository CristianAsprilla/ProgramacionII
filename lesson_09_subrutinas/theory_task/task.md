# Subrutinas y modularización

Una **subrutina** es un bloque reutilizable. Tradicionalmente, un procedimiento realiza una acción sin devolver un resultado y una función sí devuelve uno. En Python ambos se escriben con `def`; un procedimiento suele retornar `None`.

```python
def mostrar_total(total: float) -> None:
    print(f"Total: B/. {total:.2f}")

def sumar(a: float, b: float) -> float:
    return a + b
```

## Parámetros y objetos

Python comparte referencias a objetos con la función. Reasignar un parámetro no cambia la variable externa, pero modificar un objeto mutable, como una lista, sí puede observarse afuera.

```python
def agregar(lista, dato):
    lista.append(dato)  # modifica el mismo objeto
```

## Módulos y paquetes

Un archivo `.py` es un módulo. Podemos usar `import geometria` o `from geometria import area_circulo`. Un paquete organiza varios módulos en una carpeta, normalmente con `__init__.py`. Evita `from modulo import *`: hace menos claro el origen de cada nombre.

Separar responsabilidades facilita probar, reutilizar y corregir el código. Al terminar podrás distribuir un programa entre módulos y entender qué ocurre al pasar objetos como argumentos.

## Paso por valor, por referencia y en Python

En el **paso por valor**, el parámetro recibe una copia del valor que se pasa.
Cambiar el parámetro local no cambia la variable de quien llama. En el
**paso por referencia**, el parámetro actúa como un alias de la variable
externa y asignarle un nuevo valor puede cambiar esa variable.

En Python, cada parámetro queda asociado al mismo objeto que recibió la
función. El nombre local puede asociarse a otro objeto sin cambiar el nombre
externo. En cambio, si la función modifica un objeto mutable compartido, el
cambio se ve desde ambos nombres.

```python
def aumentar(numero):
    numero += 1
    return numero

def registrar(asistencia, nombre):
    asistencia.append(nombre)

total = 3
nuevo_total = aumentar(total)
print(total, nuevo_total)  # 3 4

asistencia = ["Ana"]
registrar(asistencia, "Luis")
print(asistencia)  # ['Ana', 'Luis']
```

![Al mutar la lista ambas referencias observan el cambio. Reasignar el parámetro cambia su referencia local y el nombre externo conserva la lista original.](parametros_objeto_compartido.png)

Al diseñar una función, decide si la persona que la llama espera recibir
un resultado nuevo o ver un cambio en el objeto recibido. Expresa esa
decisión en el nombre y en el contrato de la función.
