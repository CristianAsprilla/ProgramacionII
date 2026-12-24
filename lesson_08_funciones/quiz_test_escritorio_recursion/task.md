# Prueba de escritorio: recursión (factorial)

## Pregunta

¿Qué imprime este código?

```python
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))
```

## Pista

`factorial(n) = n * factorial(n-1)`, hasta llegar a `factorial(1) = 1`. `5! = 5 * 4 * 3 * 2 * 1` = ?
