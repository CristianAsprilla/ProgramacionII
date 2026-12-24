# Lección 3: Comentarios, identificadores y palabras reservadas

Ya tienes Python instalado y puedes ejecutar tu primer programa. Ahora vamos a
empezar a escribir código con **calidad**: usando **comentarios**, eligiendo
buenos **identificadores** y conociendo las **palabras reservadas** que no
puedes usar como nombres de variables.

---

## 1. Comentarios

Un **comentario** es texto que el intérprete de Python ignora. Sirve para
explicar qué hace el código, a ti mismo o a alguien que lo lea después.

### Comentarios de una línea: `#`

Empiezan con el símbolo `#` y van hasta el final de la línea.

```python
# Esto es un comentario
print("Hola") # Esto también es un comentario, al final de una línea
```

Los comentarios son útiles para:

- Explicar **por qué** se hace algo (no *qué* hace — para eso está el código).
- Desactivar temporalmente una línea de código mientras pruebas algo.
- Dejar notas para tu equipo o para tu yo del futuro.

### Docstrings: `"""..."""`

Un **docstring** es una cadena de texto (generalmente entre triple comillas
dobles) que se coloca justo al inicio de un módulo, función o clase para
documentarlo.

```python
def area_rectangulo(base, altura):
    """Calcula el área de un rectángulo.

    Los parámetros base y altura son números.
    Devuelve el producto de ambos.
    """
    return base * altura
```

Los docstrings tienen tres ventajas:

1. Sirven de documentación oficial (aparecen en herramientas como `help()`).
2. Los IDEs los usan para mostrarte ayuda mientras escribes código.
3. Pueden ser leídos por generadores automáticos de documentación.

> 💡 **Tip**: escribe docstrings para todas las funciones que declares. Es un
> hábito profesional que te va a servir en el bachillerato **y** en la
> universidad.

---

## 2. Identificadores

Un **identificador** es el nombre que le das a una variable, función, clase o
módulo. En Python hay reglas **obligatorias** y **convenciones** recomendadas.

### Reglas obligatorias

1. En los ejemplos iniciales usaremos letras (a–z, A–Z), dígitos (0–9) y
   el guion bajo (`_`). Python también admite letras de otros alfabetos.
2. **No puede empezar con un dígito**.

 ```python
 nombre = "Ana" # correcto
 _contador = 0 # correcto
 2do_trimestre = 11 # ERROR: empieza con un dígito
 ```

3. **No puede ser una palabra reservada** (las vemos en la próxima sección).
4. Distingue mayúsculas de minúsculas: `Nota` y `nota` son identificadores
 diferentes.

### Convenciones recomendadas (PEP 8)

- **snake_case** para variables y funciones: `nota_final`, `calcular_promedio`.
- **PascalCase** (o **CapWords**) para clases: `Estudiante`, `NotaMensual`.
- **UPPER_SNAKE_CASE** para constantes: `PI = 3.14159`, `MAX_INTENTOS = 3`.
- Elige nombres que expliquen qué guarda una variable. Por ejemplo,
  `edad_usuario` te dice qué dato contiene con solo leerlo.

En este curso usamos nombres descriptivos en español, como `nota_final` y
`calcular_promedio`. Puedes elegir los nombres de tus propias variables y
funciones.

En `for intento in range(3)`, tú eliges el nombre `intento`. Las palabras
`for` e `in` tienen un significado en Python, y `range` es el nombre de una
herramienta incluida en el lenguaje. También verás `i` como nombre corto
para contar las vueltas de un ciclo.

---

### Reconoce las partes de una instrucción

![En if nota_final >= 3.0, if es una palabra reservada y nota_final es un identificador. En la misma línea, el comentario empieza con # y dice Mínimo aprobatorio.](partes_instruccion.png)

Clasifica `if`, `asistencia` y el texto que comienza con `#` en este fragmento.
¿Qué nombre eligió quien escribió el código?

```python
if asistencia >= 80:  # Porcentaje mínimo
    print("Cumple")
```

## 3. Palabras reservadas

Python reserva una lista de palabras para usos especiales del lenguaje. **No
puedes usarlas como nombres de variables, funciones ni clases**.

Estas son las palabras reservadas que devuelve `keyword.kwlist`.

```
False None True and as
assert async await break
class continue def del elif
else except finally for from
global if import in is
lambda nonlocal not or
pass raise return try while
with yield
```

`match` y `case` son palabras clave **contextuales**. Python les da un
significado especial en la estructura `match/case`, pero los nombres
siguen disponibles en otros contextos. El módulo `keyword` distingue las palabras reservadas de las contextuales. Consulta la lista completa para tu versión de Python con `keyword.softkwlist`.
[Referencia léxica de Python](https://docs.python.org/3/reference/lexical_analysis.html#soft-keywords)

### ¿Cómo saber si una palabra es reservada?

Consulta el módulo `keyword`.

```python
import keyword
print(keyword.kwlist) # imprime la lista completa
print(keyword.iskeyword("for")) # True
print(keyword.iskeyword("nota")) # False
print(keyword.iskeyword("match")) # False
print(keyword.issoftkeyword("match")) # True
```

### ¿Qué pasa si intento usar una palabra reservada?

```python
for = 5 # SyntaxError: no se puede asignar a 'for'
class = "A" # SyntaxError
```

Python te avisa con un `SyntaxError` antes de ejecutar el programa.

---

## 4. Ejemplos integrados

```python
# Cálculo del promedio de tres notas en la escala de 1.0 a 5.0
NOTA_MINIMA = 1.0
NOTA_MAXIMA = 5.0
PROMEDIO_APROBACION = 3.0  # minimo aprobatorio en el colegio

def calcular_promedio(nota1, nota2, nota3):
 """Calcula el promedio simple de tres notas (escala 1.0-5.0)."""
 return (nota1 + nota2 + nota3) / 3

def aprobo(promedio):
 """Devuelve True si el promedio alcanza el minimo de aprobacion."""
 return promedio >= PROMEDIO_APROBACION

# Programa principal
nota_matematica = 4.5
nota_programacion = 4.8
nota_ingles = 4.0

promedio = calcular_promedio(nota_matematica, nota_programacion, nota_ingles)
print(f"Tu promedio es {promedio:.2f}")
```

> 📌 **Nota sobre escalas de calificación:** en el colegio de Panamá se
> usa la escala **1.0 a 5.0**, donde 3.0 es el mínimo aprobatorio. Las
> universidades suelen trabajar con escala **0 a 100**. En este curso usaremos la
> escala del colegio.

Fijate en:

- `calcular_promedio` y `aprobo` son **funciones** (snake_case).
- `NOTA_MINIMA`, `NOTA_MAXIMA`, `PROMEDIO_APROBACION` son **constantes**
 (UPPER_SNAKE_CASE).
- Cada función tiene un **docstring**.
- Los nombres son **descriptivos** y están en español.

---

## 5. Buenas prácticas y errores comunes

| ❌ Mal | ✅ Bien |
|---|---|
| `n=5` | `numero_estudiantes = 5` |
| `x = input()` | `nombre = input("Nombre: ")` |
| `if = 10` | `numero = 10` |
| `def MIFUNCION():` | `def mi_funcion():` |
| Sin comentarios ni docstrings | Una línea por bloque lógico |

---

### 📚 Para profundizar

- [PEP 8 — Guía de estilo para código Python (en inglés)](https://peps.python.org/pep-0008/)
- [Docstrings en Python (realpython.com)](https://realpython.com/documenting-python-code/)
- [Lista oficial de palabras reservadas](https://docs.python.org/3/reference/lexical_analysis.html#keywords)

<div class="hint" title="¿Qué archivos puedes ver?">

En esta lección teórica todos los archivos del proyecto están disponibles para
examinar. En la siguiente actividad (un *edu task*) vas a tener que escribir
código para contar cuántas palabras reservadas aparecen en una lista de líneas.

</div>
