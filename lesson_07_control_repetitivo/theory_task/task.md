# Sentencias repetitivas

Un ciclo repite instrucciones. `while` continúa mientras su condición sea verdadera; asegúrate de modificar la variable de control para evitar un ciclo infinito.

```python
cuenta = 3
while cuenta > 0:
    print(cuenta)
    cuenta -= 1
```

`for` recorre elementos. `range(inicio, fin, paso)` genera enteros sin incluir `fin`: `range(1, 6)` produce del 1 al 5.

```python
for estacion in range(1, 4):
    print("Estación", estacion)
```

`break` termina el ciclo; `continue` salta a la próxima vuelta. Úsalos con intención, porque demasiados saltos dificultan seguir el programa.

```python
for numero in range(1, 10):
    if numero == 7:
        break
    if numero % 2 == 0:
        continue
    print(numero)
```

Los ciclos pueden anidarse. Por ejemplo, uno recorre filas y otro columnas; el ciclo interno se completa por cada vuelta del externo.

Al terminar podrás escoger entre `while` y `for`, controlar un ciclo y resolver secuencias numéricas.

## Condición al inicio o al final

Un `while condicion` comprueba la condición antes de ejecutar el cuerpo.
Puede ejecutarse cero veces. Un `do-while`, en lenguajes que lo ofrecen,
ejecuta primero el cuerpo y luego comprueba si debe repetir. Por eso el cuerpo
se ejecuta al menos una vez.

Python expresa ese orden con `while True` y una salida con `break`. Es útil
cuando debes pedir una opción antes de saber si la persona quiere seguir.

```python
while True:
    opcion = input("Escribe S para salir: ")
    if opcion == "S":
        break
```

![Leer una opción y comprobar si es S. Si lo es, terminar. Si no, volver a leer una opción.](flujo_ciclo_poscondicion.png)

Antes de programar, usa el diagrama para predecir cuántas lecturas ocurren si escribes `S` de inmediato y si escribes `A` y luego `S`. El pseudocódigo debe seguir el mismo orden.

```text
REPETIR
    LEER opcion
MIENTRAS opcion sea distinta de "S"
```

Completa la traza para `A` seguida de `S`. Usa una fila por lectura.

| Vuelta | Opción leída | ¿Es `S`? | Siguiente acción |
| --- | --- | --- | --- |
| 1 | `A` | No | Volver a leer |
| 2 | | | |

Para depurar el ciclo, comprueba primero el caso en que el cuerpo se ejecuta una sola vez.
