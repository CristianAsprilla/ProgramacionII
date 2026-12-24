# Paso 6: integrar todo

En este paso final vas a **integrar todos los pasos anteriores** en una sola aplicación.

## Objetivo

Implementa `main()` que:

1. Pide el nombre (con validación del paso 5)
2. Pide la edad (con validación del paso 5)
3. Pide el peso (en kg)
4. Pide la altura (en metros)
5. Calcula el IMC (paso 4)
6. Determina la categoría del IMC (paso 4)
7. Muestra una tarjeta completa con todos los datos

## Formato esperado de salida

```
========================================
   TARJETA DE PRESENTACION DEL ESTUDIANTE
========================================
Nombre:           Maria
Edad:             17 anos
Peso:             70.0 kg
Altura:           1.75 m
IMC:              22.86 (normal)
========================================
```

## Pistas

- La plantilla importa las funciones de los pasos anteriores. Usa
  `pedir_nombre_valido()` para el nombre y `leer_edad()` para la edad.
- Usa un bucle principal o llamadas directas según lo que te resulte más claro.
- **Check** usa los datos ficticios del ejemplo y verifica que la tarjeta incluya nombre, edad, peso, altura e IMC. Completa primero las funciones que importas de los pasos anteriores.

## ¿Cómo probar?

Haz clic en **Check**. Para probar interactivamente, abre la terminal en la
raíz del curso y ejecuta `python -m course_guided_project_i_basico.sixth_task.main`.
Usa datos inventados y prueba también una edad fuera de rango.
