# Presentaciones de Programación II

Hay una presentación por trimestre. Cada lección incluye el objetivo, un
ejemplo para ejecutar en vivo, una predicción, una actividad de aula y una
pregunta de cierre.

| Presentación | Fuente | Contenido |
| --- | --- | --- |
| Trimestre I | [trimestre-1-fundamentos.tex](trimestre-1-fundamentos.tex) | Lecciones 1 a 5 y Tarjeta de presentación |
| Trimestre II | [trimestre-2-control-y-funciones.tex](trimestre-2-control-y-funciones.tex) | Lecciones 6 a 10 y Calculadora de notas |
| Trimestre III | [trimestre-3-colecciones.tex](trimestre-3-colecciones.tex) | Lecciones 11 a 15 e Inventario escolar |
| Clase piloto | [01-historia-y-paradigmas.tex](01-historia-y-paradigmas.tex) | Lección 1 por separado |

Las [notas docentes](NOTAS_DOCENTES.md) traen los tiempos, los resultados de
cada ejemplo, los errores frecuentes y la evidencia que se puede recoger.

## Editar y compilar

Las diapositivas usan los diagramas de las lecciones. Conserva la estructura
de carpetas para que LaTeX los encuentre. Con
[Tectonic](https://tectonic-typesetting.github.io/) instalado, ejecuta desde
la raíz:

```bash
mkdir -p outputs/programacionii-presentaciones
cd docs/presentaciones
for fuente in 01-*.tex trimestre-*.tex; do
  tectonic --untrusted -o ../../outputs/programacionii-presentaciones "$fuente"
done
```

La primera compilación descarga los paquetes de LaTeX y puede tardar varios
minutos. Después se puede compilar sin conexión con `--only-cached`.

`tema.tex` define los colores y los tipos de diapositiva. `leccion-01.tex` se
comparte entre la clase piloto y el primer trimestre. Los programas que se
muestran están en `ejemplos/` y se pueden ejecutar.

La [línea de tiempo original](linea-tiempo.svg) es editable. El retrato de
Guido van Rossum es de Daniel Stroud y conserva su licencia
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
[Archivo original del retrato](https://commons.wikimedia.org/wiki/File:Guido-portrait-2014.jpg)
