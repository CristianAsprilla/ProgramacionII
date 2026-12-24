# IA generativa de código: uso crítico

Asistentes como GitHub Copilot, Codeium, Cursor y JetBrains AI pueden sugerir código, explicar errores y proponer pruebas. Son herramientas de apoyo: pueden producir respuestas incorrectas, inseguras o incompatibles con tu proyecto. Tú sigues siendo responsable del resultado.

## Un buen prompt

Incluye: objetivo, lenguaje y versión, entradas y salidas, restricciones y ejemplos. En vez de «haz una función», pide: «En Python 3.10, crea una función que reciba una nota de 0 a 100, devuelva A–F, rechace valores inválidos y agrega pruebas para los límites».

No compartas contraseñas, tokens, datos personales de estudiantes ni código confidencial. Revisa también licencias y políticas del colegio antes de usar servicios externos.

## Verificar antes de confiar

1. Lee cada línea y explica qué hace.
2. Ejecuta casos normales, límites y entradas inválidas.
3. Compara el resultado con el enunciado y la documentación oficial.
4. Usa el depurador o mensajes temporales para localizar errores.
5. Simplifica el código y elimina dependencias innecesarias.

Si no puedes explicar una solución, todavía no está lista para entregar. La IA acelera el trabajo, pero el razonamiento, la verificación y la autoría responsable son tuyos.

## Laboratorio de verificación

Trabaja con el ejemplo incluido en el curso y tu intérprete de Python. El
enunciado pide calcular el promedio de notas entre 1.0 y 5.0. La función
debe devolver `None` si recibe una lista vacía y lanzar `ValueError` si
alguna nota está fuera del rango.

Este fragmento fue escrito con ayuda de IA para que lo revises. Incluye
defectos deliberados.

```python
def promedio_propuesto(notas):
    return sum(notas) / len(notas)
```

1. Escribe en papel un prompt que especifique el comportamiento esperado
   e incluya un ejemplo normal y un caso límite.
2. Anota el resultado que debería producir cada entrada: `[3.0, 5.0]`,
   `[]`, `[1.0, 5.0]` y `[5.1]`. Ejecuta la propuesta incluida y registra
   qué devuelve o qué excepción aparece en cada caso.
3. Escribe tu versión en otra función. Prueba los mismos datos en las dos
   versiones y agrega un caso que compruebe el límite inferior (`[0.9]`).
4. Entrega tu prompt, ambas versiones y una tabla con lo esperado, lo
   observado antes y el resultado de la corrección. Explica qué líneas
   explican cada defecto y qué casos comprueban tu solución.

El docente puede mostrar una generación en clase con los mismos datos
ficticios. Las actividades y la entrega se completan con el fragmento incluido.
