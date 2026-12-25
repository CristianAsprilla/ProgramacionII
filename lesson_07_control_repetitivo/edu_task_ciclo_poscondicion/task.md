# Ciclo con condición al final

Una tiendita escolar registra montos de venta hasta recibir `0`. Completa
`sumar_ventas()`. Lee un entero por vuelta con `int(input())`. Al recibir
`0`, devuelve el total de los montos recibidos hasta ese momento. Los montos
anteriores al cero son positivos.

Usa `while True` y comprueba la condición de salida después de la lectura.
En otros lenguajes, un ciclo `do-while` evalúa la condición después del
cuerpo. Python puede expresar esa secuencia con `while True` y `break`.

Traza primero el algoritmo en papel con las columnas **monto leído** y
**total acumulado**. Para `12, 8, 0` el total es `20`. Para `0` la función
lee una vez y devuelve `0`. Después de pasar **Check**, explica a una
compañera o compañero qué ocurre si la lectura se mueve fuera del ciclo.
