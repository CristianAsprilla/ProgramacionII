# Práctica: evaluar una expresión posfija

En una expresión posfija, el operador aparece después de sus operandos.
Por ejemplo, `3 4 + 2 *` representa `(3 + 4) * 2` y da `14`.

Completa `evaluar_posfija(expresion)`. Recibe una expresión válida con
enteros y operadores `+`, `-` o `*`, separados por espacios. Recorre los
elementos de izquierda a derecha y usa una lista como pila.

1. Si encuentras un entero, apílalo.
2. Si encuentras un operador, extrae primero el operando derecho y después el
   izquierdo. Aplica el operador y apila el resultado.
3. Devuelve el único valor que queda en la pila.

Traza el contenido de la pila después de cada elemento de `8 3 - 2 *`.
El resultado debe ser `10`. Verifica el orden de los operandos en la resta.
