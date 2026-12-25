# Ejercicio: prueba de escritorio de paradigmas

En esta actividad vas a "leer" código como si fueras el computador, identificar el paradigma y predecir su comportamiento. Esto se llama **prueba de escritorio** y es una habilidad fundamental para programar.

## Objetivo

Implementa `predecir_output(codigo, lenguaje)` que reciba un fragmento de código y un lenguaje, y retorne una descripción de su comportamiento según el paradigma detectado.

## Como funciona

| Si el código contiene... | El paradigma es... |
|--------------------------|--------------------|
| `class`, `self` | POO (orientado a objetos) |
| `lambda`, `map`, `filter` | Funcional |
| `for`, `while`, asignaciones | Imperativo |

## Pistas

- Convierte el código a minúsculas antes de buscar.
- Devuelve cadenas de texto como "poo", "funcional" o "imperativo".
- Si hay varios paradigmas, prioriza POO > funcional > imperativo.

## ¿Cómo probar?

Haz clic en **Check** y verifica que las 4 pruebas pasen.
