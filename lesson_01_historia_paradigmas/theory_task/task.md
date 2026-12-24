# Lección 1: Historia y paradigmas de los lenguajes de programación

¡Bienvenido a **Programación II**! Antes de escribir una sola línea de código, vale la pena
preguntarse: ¿de dónde vienen los lenguajes de programación y por qué existen tantos?

En esta lección vamos a recorrer dos ideas fundamentales:

1. Una mirada rápida a la **historia** de los lenguajes de programación.
2. Los **paradigmas** de programación, que son las distintas formas en que podemos
 pensar y organizar la solución a un problema.

## Antes de empezar

Necesitas acceso a una computadora con PyCharm, el complemento JetBrains
Academy y Python 3.15. El curso usa `uv` para preparar el entorno y viene
con las actividades y pruebas necesarias. La lección 2, «Ambiente de
desarrollo», explica cómo comprobar tu instalación.

## Cómo practicar por tu cuenta

Con la teoría, los ejemplos y Python puedes completar las actividades,
incluida la revisión de código de la lección sobre IA. Sigue este orden:

1. **Predice.** Lee el enunciado, anota la entrada y escribe qué salida
   esperarías para un ejemplo sencillo.
2. **Programa.** Prueba primero una parte pequeña. Si te atoras, vuelve al
   ejemplo de la lección y simula el programa con valores en papel.
3. **Comprueba.** Ejecuta tu ejemplo y usa **Check**. Lee qué caso falló,
   revisa los valores con el depurador o con un `print` temporal y vuelve a probar.
4. **Explica.** Guarda un ejemplo que funcione y otro que te haya servido
   para depurar. Explica qué cambiaste y cómo lo verificaste.

Al final de cada proyecto encontrarás un reto individual. En esos retos
trabaja sin asistentes de IA y consulta las lecciones cuando lo necesites.
Lleva tu código, una prueba propia y la traza solicitada a la revisión en clase.

---

## 1. Una historia muy breve

La programación tal como la conocemos es relativamente joven. Estos son algunos hitos
que cualquier programador debería reconocer:

![Hitos en orden cronológico. En 1843, Ada Lovelace documenta un algoritmo. En 1957, IBM publica FORTRAN para cálculos científicos. En 1964, Dartmouth desarrolla BASIC para facilitar el acceso a la programación. En 1991, Guido van Rossum publica Python.](linea_tiempo_programacion.png)

**Lee la línea de tiempo.** ¿Cuál de los hitos se relaciona más directamente
con facilitar el acceso de estudiantes a la programación? Justifica tu
respuesta con un detalle del diagrama. Después compara los propósitos de
esos lenguajes al practicar con el [material de Dartmouth](https://exhibits.library.dartmouth.edu/s/dtss/page/people)
y la [historia de FORTRAN de IBM](https://www.ibm.com/history/fortran).

### Los orígenes

- **Ada Lovelace (1843)** documentó un algoritmo para calcular números de
  Bernoulli con la máquina analítica de Charles Babbage. Sus notas muestran
  instrucciones y repeticiones para una máquina que todavía era un diseño.
  [Science Museum de Oxford](https://hsm.ox.ac.uk/node/2750441)
- **Plankalkül (1948)**: creado por Konrad Zuse, es considerado el primer lenguaje de
 programación de alto nivel, aunque nunca se implementó en su época.

### La era de los lenguajes "clásicos"

- **FORTRAN (1957)**: uno de los primeros lenguajes de alto nivel usados masivamente,
 pensado para cálculos científicos.
- **LISP (1958)**: introduce ideas que hoy asociamos con la programación funcional.
- **COBOL (1959)**: muy usado en sistemas bancarios y administrativos; sus descendientes
 todavía corren en muchos bancos.
- **BASIC (1964)**: creado para que estudiantes aprendieran a programar de forma
 sencilla y marcó la entrada de mucha gente al mundo de la programación.
- **C (1972)**: diseñado por Dennis Ritchie en los laboratorios Bell. Su influencia es
 enorme: el propio Python, el sistema operativo Unix y muchísimas bases de software
 moderno están escritos en C o en lenguajes "estilo C".

### La era moderna

- **C++ (1985)**: añade Programación Orientada a Objetos a C.
- **Python (1991)**: creado por Guido van Rossum con un enfoque claro en la
 **legibilidad**. Hoy es uno de los lenguajes más usados en educación, ciencia de
 datos, automatización y desarrollo web.
- **Java (1995)**: populariza la idea de "escribir una vez, ejecutar en cualquier lugar"
 con la máquina virtual.
- **JavaScript (1995)**: creado en diez días, se convirtió en el lenguaje de la web.
- **Kotlin (2011)**: lenguaje moderno que se usa como alternativa a Java, especialmente
 en Android.

#### Guido van Rossum y el origen de Python

<img src="guido-van-rossum.jpg" width="420" alt="Guido van Rossum, creador de Python">

_Guido van Rossum en 2014. Foto de Daniel Stroud, [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Guido-portrait-2014.jpg), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)._

Guido van Rossum es un programador neerlandés. En 1989 empezó a crear
Python en el centro de investigación CWI, donde había trabajado con el
lenguaje ABC. Publicó Python en febrero de 1991. Cuando observes la sangría
de un ejemplo del curso, fíjate en cómo te permite reconocer qué líneas
pertenecen al mismo bloque. [Relato de Guido sobre el origen de Python](https://docs.python.org/3/faq/general.html#why-was-python-created-in-the-first-place)

---

## 2. Paradigmas de programación

Un *paradigma* es una forma de pensar y estructurar la solución a un problema. No son
"estilos" que se eligen por gusto: cada uno tiene herramientas que se adaptan mejor a
ciertos tipos de problemas.

### Imperativo (o procedural)

- El programa se describe como una **secuencia de instrucciones** que cambian el estado
 de la memoria.
- Lenguajes: **C, Pascal, BASIC**.
- Ejemplo mental: una receta de cocina paso a paso.

```c
int total = 0;
for (int i = 1; i <= 10; i++) {
 total = total + i;
}
```

### Orientado a Objetos (POO)

- Organiza el código en **objetos** que tienen datos (atributos) y comportamientos
 (métodos).
- Lenguajes: **Java, C++, Python, Kotlin**.
- Ejemplo mental: modelar un problema como entidades del mundo real (un `Estudiante`,
 un `Curso`, una `Nota`).

```python
class Estudiante:
    def __init__(self, nombre):
        self.nombre = nombre
        self.notas = []

    def agregar_nota(self, nota):
        self.notas.append(nota)
```

### Funcional

- El programa se construye **componiendo funciones**, evitando cambiar el estado
 siempre que sea posible.
- Lenguajes: **Haskell, Lisp, Erlang**, y características funcionales presentes en
 Python y JavaScript.
- Ejemplo mental: una línea de ensamblaje donde cada función transforma datos.

```python
numeros = [1, 2, 3, 4, 5]
cuadrados = list(map(lambda x: x * x, numeros))
```

### Lógico (declarativo)

- Describes **qué quieres** que se cumpla, no los pasos para conseguirlo. El motor
 resuelve los detalles.
- Lenguajes: **Prolog**.
- Se usa en inteligencia artificial, sistemas expertos y reglas de negocio.

### Otros paradigmas importantes

- **Scripting**: pensado para automatizar tareas (Python, Bash, JavaScript).
- **Reactivo**: para manejar flujos de eventos en tiempo real (Kotlin Flow, RxJS).
- **Multi-paradigma**: muchos lenguajes modernos te dejan mezclar paradigmas.
 **Python** es un buen ejemplo: puedes programar de forma imperativa, funcional o
 con objetos en el mismo archivo.

### Predice una salida en Python

En este ejemplo, cada vuelta del ciclo cambia el valor de `total`.
Calcula los valores intermedios antes de ejecutar el programa.

```python
total = 0
for cantidad in [3, 2, 5]:
    total += cantidad
print(total)
```

¿Qué imprime el programa? ¿Por qué este ejemplo ilustra el enfoque
imperativo? Prueba una variante con una lista vacía.

---

## 3. ¿Por qué importa esto en Programación II?

Porque cuando elegimos un lenguaje (o un paradigma) **estamos eligiendo una forma de
pensar**. En este curso usaremos **Python**, que es multi-paradigma, pero los conceptos
que aprendas aquí te servirán cuando más adelante trabajes con Java, C++ o cualquier
otro lenguaje.

En la siguiente actividad (un *cuestionario*) vas a poner a prueba qué tan claros te quedaron
los conceptos de paradigmas.

---

### 📚 Para profundizar

- [Historia de los lenguajes de programación](https://es.wikipedia.org/wiki/Historia_de_los_lenguajes_de_programaci%C3%B3n)
- [Paradigma de programación](https://es.wikipedia.org/wiki/Paradigma_de_programaci%C3%B3n)
- Documentación oficial de Python: [python.org](https://www.python.org/)

<div class="hint" title="¿Qué archivos puedes ver?">

En esta lección teórica todos los archivos del proyecto están disponibles para
examinar. En lecciones prácticas verás menos archivos porque algunos contendrán
las pruebas del ejercicio.

</div>
