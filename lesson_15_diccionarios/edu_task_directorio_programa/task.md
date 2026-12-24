# Ejercicio: directorio del programa académico

En esta actividad vas a aplicar lo aprendido sobre **diccionarios** para representar información estructurada de un programa académico.

## Objetivo

Implementa la función `directorio_programa()` que devuelva un diccionario con datos básicos de un programa de **Bachillerato Técnico** de Panamá.

## Claves requeridas

El diccionario devuelto debe tener al menos estas 4 claves:

| Clave | Valor esperado (ejemplo) |
|-------|--------------------------|
| `carrera` | `"Bachillerato Tecnico"` |
| `instituto` | `"Colegio Panama"` |
| `modalidad` | `"Cientifico-tecnologica"` |
| `duracion` | `"3 anos"` |

## Ejemplo de uso

```python
>>> directorio_programa()
{'carrera': 'Bachillerato Tecnico', 'instituto': 'Colegio Panama',
 'modalidad': 'Cientifico-tecnologica', 'duracion': '3 anos'}
```

## Pistas

- Puedes usar la sintaxis `{"clave": "valor", ...}` para crear el diccionario.
- Todos los valores son strings.
- Puedes agregar más claves si quieres (ciudad, lema, etc.) pero las 4 indicadas son obligatorias.

## ¿Cómo probar?

Haz clic en **Check** y comprueba que pasan las pruebas.