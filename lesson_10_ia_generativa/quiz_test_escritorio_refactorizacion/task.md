# Quiz de escritorio: refactorización

## Pregunta

Observa este código redundante:

```python
precio1 = 100
precio2 = 200
precio3 = 50
total = (precio1 + precio2 + precio3) * 1.07
print(total)

otro_total = (50 + 30 + 20) * 1.07
print(otro_total)
```

¿Cuál es la mejor forma de refactorizarlo?

## Pista

La refactorización busca hacer el código más legible y mantenible. Extraer lógica repetida a una función nombrada es la mejor práctica.