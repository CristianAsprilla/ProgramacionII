# Estado del clima en Panamá con match/case

En este ejercicio vas a traducir códigos para dos estaciones y dos estados del tiempo.

Implementa un programa en `main.py` que lea un código numérico desde la entrada estándar y muestre la etiqueta correspondiente usando `match`/`case`.

| Código | Etiqueta     |
|--------|--------------|
| 1      | `Seca`       |
| 2      | `Lluviosa`   |
| 3      | `Lluvioso`   |
| 4      | `Soleado`    |

Si el código está fuera de 1–4, imprime `Código inválido`.

Por ejemplo, para la entrada `3` la salida debe ser:

```
Lluvioso
```

> Tip: usa `match`/`case` (introducido en Python 3.10) y un caso `_` para el manejo por defecto.
