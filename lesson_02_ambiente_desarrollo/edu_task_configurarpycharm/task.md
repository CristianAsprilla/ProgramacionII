# Comprueba la compatibilidad de una versión de Python

Antes de comenzar a programar conviene verificar que el intérprete y el IDE sean compatibles. PyCharm permite crear proyectos, elegir un intérprete y ejecutar los archivos desde un mismo lugar.

## Tu tarea

Implementa `validar_version_python(version_info)`. La función debe devolver:

- `True` cuando la versión sea Python 3.10 o posterior.
- `False` cuando sea Python 3.9, Python 2.7 o cualquier versión anterior.

`version_info` se recibe como una tupla, por ejemplo `(3, 10, 0)`. En la ejecución normal su valor predeterminado es `sys.version_info`; el parámetro facilita probar varias versiones sin cambiar la computadora.

### Recordatorio para PyCharm

1. Abre esta actividad del curso en PyCharm.
2. Comprueba que el intérprete del curso use Python 3.15, como indica la lección.
3. Ejecuta `main.py` para comprobar el entorno real.
4. Usa **Check** para probar la función con otras versiones simuladas.

La función comprueba si una versión incluye las características disponibles
desde Python 3.10. Compara los componentes numéricos de la versión. Las pruebas
incluyen la versión mínima y versiones anteriores.
