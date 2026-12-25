# Prueba de escritorio: parámetros por defecto

## Pregunta

¿Qué imprime este código?

```python
def saludar(nombre="Maria"):
    print("Hola, " + nombre)

saludar("Ana")
```

## Pista

Cuando llamas a una función con argumento, ese argumento **reemplaza** al valor por defecto. `saludar("Ana")` usa `"Ana"`, no `"Maria"`.
