# Estructuras de control alternativas

Los programas toman decisiones. En Python, `if` ejecuta un bloque cuando una condición es verdadera; `elif` permite probar alternativas y `else` cubre el resto.

```python
temperatura = 31
if temperatura >= 35:
    print("Alerta de calor")
elif temperatura >= 25:
    print("Día cálido")
else:
    print("Día fresco")
```

Una alternativa **simple** ejecuta una acción cuando se cumple la condición
(`if`). Una alternativa **doble** elige entre dos caminos (`if/else`).
Una alternativa **múltiple** puede usar `elif` para decidir entre varios rangos,
como en el ejemplo, o `match/case` para elegir entre opciones concretas.

## Comparar valores

Usamos `==` (igual), `!=` (distinto), `<`, `>`, `<=` y `>=`. No confundas `==` con `=`, que asigna un valor. Las condiciones se combinan con `and`, `or` y `not`.

PyCharm puede dibujar unidos los dos caracteres de un operador en este panel. En el teclado siempre se escriben por separado y sin espacio: «mayor o igual» es el signo `>` seguido de `=`.

### ¿Qué sucede justo en el mínimo?

![La decisión nota mayor o igual que 3.0 tiene dos ramas. La nota 3.0 alcanza el mínimo y la nota 2.9 queda por debajo.](decision_umbral.png)

Sigue en el diagrama la ruta de `2.9` y la de `3.0`. Predice qué mensaje mostraría el programa para `3.1`. Después cambia la condición a `nota > 3.0` y comprueba qué ocurre justo en el límite.

```python
nota = 3.0
if nota >= 3.0:
    print("Alcanza el mínimo")
else:
    print("Queda por debajo")
```

## Anidación

Un `if` puede estar dentro de otro. La sangría indica qué instrucciones pertenecen a cada bloque. Evita demasiados niveles: suelen volver difícil la lectura.

```python
tiene_pasaje = True
edad = 16
if tiene_pasaje:
    if edad < 18:
        print("Entrada de estudiante")
```

## Selección con match/case

Desde Python 3.10, `match` compara un valor con varios casos, parecido al *switch* de otros lenguajes. El caso `_` funciona como opción predeterminada.

```python
dia = 1
match dia:
    case 1:
        print("Lunes")
    case 2:
        print("Martes")
    case _:
        print("Otro día")
```

Al terminar podrás elegir la estructura adecuada y construir decisiones claras para situaciones como clasificar notas.
