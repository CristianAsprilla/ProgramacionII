# Reto: comparar dos versiones de código

Lee dos fragmentos de Python de la entrada estándar. La primera línea vacía
separa los fragmentos y una línea que contiene solo `FIN` termina la lectura.
Compara las líneas en la misma posición y conserva su sangría, incluso al
mostrarlas.

Si hay diferencias, imprime `Diferencias encontradas:` y después una línea por
diferencia. Numera desde 1 y representa cada línea con `repr(linea)`. Escribe
`(no existe)` si la posición falta en una versión. Si ambas versiones coinciden,
imprime `Sin diferencias.`.

Con la entrada:

```text
def suma(a, b):
    return a + b

def suma(a, b):
    x = a + b
    return x
FIN
```

Debes obtener:

```text
Diferencias encontradas:
Linea 2: '    return a + b' vs '    x = a + b'
Linea 3: (no existe) vs '    return x'
```

Lee una línea a la vez y comprueba si es `FIN` antes de guardarla. Quita los
saltos de línea con `rstrip("\r\n")` para conservar la sangría y los
espacios. Recorre tantas posiciones como tenga el fragmento más largo.
