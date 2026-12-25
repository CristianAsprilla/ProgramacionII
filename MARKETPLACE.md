# Publicar Programación II en JetBrains Marketplace

**Programación II** es un curso de Python en español para undécimo grado
del Bachillerato en Tecnología Informática de Panamá. JetBrains Academy
genera el archivo de curso que se puede importar en PyCharm o enviar a
Marketplace. Usa la exportación del complemento desde el proyecto de
autor. [Publicar un curso con JetBrains Academy](https://www.jetbrains.com/academy/teaching/)

## Preparar el archivo

El archivo vigente es `outputs/programacionii-academy/ProgramacionII-Academy-2026-12-24.1.zip`. Se
genera en el equipo de autor y queda fuera del repositorio. Incluye 184 actividades y los archivos de configuración de `uv`.

1. Abre el repositorio de autor en PyCharm con el complemento JetBrains
   Academy. Selecciona la `.venv` del proyecto. La configuración de `uv`
   fija la rama de Python 3.15.
2. Usa **Create Course Archive** en las acciones de **Course Creator**.
   Guarda el resultado como `ProgramacionII-Academy.zip`. El archivo
   contiene las lecciones, proyectos, tareas y pruebas del curso.
3. Importa ese mismo archivo con **My Courses → Open Course from Disk**
   en un directorio nuevo. Confirma que aparecen las 15 lecciones y los
   tres proyectos. Prueba al menos una tarea de cada tipo evaluable
   (cuestionario, salida y `unittest`), un paso que reutiliza funciones de
   otro y un diagrama. Comprueba que una entrega incompleta recibe
   retroalimentación y que una correcta se marca como resuelta.
4. Prueba el archivo con una cuenta de estudiante en un equipo del colegio.
   El [procedimiento de instalación del laboratorio](docs/INSTALACION_LABORATORIO.md)
   indica cómo preparar el intérprete y qué verificar.

[Guía del estudiante](https://plugins.jetbrains.com/plugin/10081-jetbrains-academy/docs/learner-start-guide.html?section=Kotlin+Course+mp)

El ZIP actualizado se importó en PyCharm 2026.3.1 como estudiante con Python
3.15.2. En «Hola, mundo», **Check** rechazó la plantilla sin salida y aceptó
el saludo exacto. En el reto de asistencia, rechazó el uso de `>` para
contar los días que alcanzan el mínimo y aceptó la corrección con `>=`.

Al importar ese ZIP, PyCharm mostró un aviso al intentar instalar el
`requirements.txt` vacío con `pip` en el entorno de uv. El archivo se retiró
del proyecto de autor.

El 24 de diciembre de 2026 se exportó de nuevo con el complemento JetBrains
Academy 2026.10 y PyCharm 2026.3.2. La importación en una carpeta vacía creó
las 18 unidades y las 184 actividades. Falta repetir **Check**, un
cuestionario y un diagrama en la interfaz con este archivo, y validar la
instalación en un equipo del colegio.

### Exportar sin abrir la interfaz

El comando `createCourse --local` del complemento exporta el proyecto de
autor con el mismo generador que **Create Course Archive** y lo importa en
una carpeta nueva. El ZIP intermedio aparece como `course_archive_*.zip` en
la carpeta temporal de Java y hay que copiarlo antes de que termine.

```bash
pycharm.sh createCourse --local "$autor" /ruta/a/carpeta-nueva
```

Define la propiedad `project.python.interpreter` con un Python del sistema
en las opciones de la máquina virtual de PyCharm.

## Ficha para la siguiente actualización

- **Título de catálogo**. Computer Programming II.
- **Idioma y nivel:** español, inicial.
- **Licencia del repositorio:** [MIT](LICENSE). Para usar esa licencia en
  el formulario, verifica que el enlace público al código corresponda al
  material que vas a publicar.
- El título y la primera frase de la descripción están en inglés. El
  resto de la descripción, las lecciones y la evaluación están en español.
  [Lista de aprobación de cursos](https://github.com/jetbrains-academy/.github/blob/main/marketplace_checklist.md)
- **Medios sugeridos:** capturas del curso en modo estudiante con un
  diagrama, un resultado de **Check** y la secuencia de un proyecto guiado.
  [Guía de presentación de Marketplace](https://plugins.jetbrains.com/docs/marketplace/best-practices-for-listing.html)

## Enviar a Marketplace

1. Abre el proyecto de autor en PyCharm e inicia sesión en el IDE con la
   cuenta de JetBrains responsable del curso. El perfil de **Vendor**
   debe corresponder al indicado en `course-info.yaml`.
2. En **Course Creator**, ejecuta **Upload Course on Marketplace**.
   También puedes encontrar la acción buscando su nombre desde **Find Action**.
3. Confirma que PyCharm informa que el curso se cargó y revisa el estado
   en Marketplace. JetBrains revisa el curso antes de hacerlo público.

[Publicación de cursos con JetBrains Academy](https://www.jetbrains.com/academy/teaching/)
· [Revisión de Marketplace](https://plugins.jetbrains.com/docs/marketplace/jetbrains-marketplace-approval-guidelines.html)

## Actualizar la ficha existente

La versión 1 fue enviada el 8 de diciembre de 2026. La ficha del curso es
la [37186](https://plugins.jetbrains.com/plugin/37186-programaci-n-ii/edit).
La página de autor ofrece **Upload Update** para un ZIP de curso y la
descripción está bloqueada mientras la versión inicial se revisa.

Las 106 actividades de programación tienen soluciones de referencia.
La [guía del docente](docs/soluciones_autor/README.md) permite preparar la
copia para validar y la copia para exportar las 103 prácticas. El ZIP
estudiantil contiene las plantillas de los tres retos supervisados.

1. Ejecuta **Check all tasks** en la copia docente. Abre en PyCharm la copia
   para estudiantes, usa **Create Course Archive** y comprueba la
   importación del ZIP resultante.
2. Sube ese ZIP con **Upload Update** desde la ficha existente. Para usar
   **Update Course on Marketplace** desde PyCharm, conserva
   `course-remote-info.yaml` con el identificador de esa ficha en la copia
   para estudiantes. Comprueba que el portal registre allí la nueva versión.

[Comprobación de todas las tareas](https://blog.jetbrains.com/education/2022/10/27/edutools-plugin-2022-10-available/)
· [Actualizaciones en Marketplace](https://plugins.jetbrains.com/docs/marketplace/plugin-updates.html)
