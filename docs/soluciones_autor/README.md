# Soluciones de referencia para JetBrains Academy

Los parches contienen las soluciones de referencia y los rangos con los que
JetBrains Academy reconstruye las plantillas al exportar el curso. Las
103 prácticas de las lecciones y los proyectos guiados entran en el archivo
estudiantil. Las tres soluciones de evaluación, en
`evaluaciones-reservadas.patch`, se aplican en una segunda copia que conserva
el docente.

Los archivos `.patch` quedan fuera del repositorio público. Vienen en el
paquete docente reservado, que se extrae sobre la misma carpeta
`ProgramacionII` del paquete público.

## Preparar una copia Linux para PyCharm

Desde la raíz de Programación II, crea una copia para generar el ZIP de
estudiantes y otra para ejecutar las pruebas con todas las respuestas.

```bash
parches="$PWD/docs/soluciones_autor"
practicas=("$parches"/lecciones-*.patch "$parches/proyectos-guiados.patch")
autor=$(mktemp -d)
docente=$(mktemp -d)
rsync -a --exclude='.git/' --exclude='.idea/' --exclude='.venv*/' \
  --exclude='.coursecreator/' --exclude='.agents/' --exclude='.codex/' \
  --exclude='.aws/' --exclude='.remember/' --exclude='docs/' \
  --exclude='outputs/' --exclude='__pycache__/' --exclude='*-remote-info.yaml' \
  ./ "$autor/"
(cd "$autor" && git apply --check "${practicas[@]}" && git apply "${practicas[@]}") &&
  rsync -a "$autor/" "$docente/" &&
  (cd "$docente" && git apply "$parches/evaluaciones-reservadas.patch") &&
  uv run --locked python herramientas/verificar_curso.py "$docente"
```

La comprobación actual ejecuta las 106 actividades de programación y sus
427 casos. En las actividades de salida deja abierta la entrada y compara
el resultado completo, con sus saltos de línea, como hace JetBrains Academy.
Las pruebas se ejecutan desde la carpeta de cada actividad con la raíz del
curso en la ruta de importación para que los pasos guiados encuentren el
código de los pasos anteriores.

En PyCharm, abre la ruta de `$docente`. En el árbol **Course**, haz clic
derecho en la raíz y selecciona **Course Creator → Check Selected Tasks**.
Al seleccionar la raíz se revisa el curso completo.

Para generar el archivo para estudiantes, abre la ruta de `$autor` y usa
**Course Creator → Create Course Archive**. Importa el resultado en una
carpeta nueva y comprueba el flujo de «Hola, mundo». Las tres evaluaciones
en ese archivo tienen las plantillas iniciales.

Para enviar una actualización usa la [guía de Marketplace](../../MARKETPLACE.md).
