# Ejercicio: validar identificadores en Python

En esta actividad comprobarás si un nombre se puede usar como identificador en Python.

## Objetivo

Implementa `es_identificador_valido(nombre)`. Devuelve `True` cuando la cadena
pueda usarse como nombre de variable, función o clase en Python.

## Reglas de identificadores válidos

1. El nombre debe cumplir la sintaxis de un identificador. Una letra o un
   guion bajo pueden iniciar el nombre. Los dígitos que usamos en este
   ejercicio solo pueden aparecer después del primer carácter.
2. Una palabra reservada como `class` da un resultado falso. Una palabra
   contextual como `match` se puede usar como nombre de variable.

## Ejemplos

```python
>>> es_identificador_valido("edad")
True

>>> es_identificador_valido("2edad")
False

>>> es_identificador_valido("mi-variable")
False
```

## Pistas

- Usa `nombre.isidentifier()` para comprobar la sintaxis, incluso si el
  nombre contiene letras con tilde.
- Importa `keyword` y usa `keyword.iskeyword(nombre)` para comprobar si
  el nombre es una palabra reservada.

## ¿Cómo probar?

Haz clic en **Check**. También puedes comprobar qué ocurre con
`"año"`, `"match"` y `"class"` antes de revisar tus resultados.
