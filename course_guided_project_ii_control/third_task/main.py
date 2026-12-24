"""Paso 3: el menu interactivo.

Este paso integra las funciones de los pasos anteriores en un menu
que el usuario controla desde la terminal.
"""

# Importamos todo lo del paso 1 y paso 2
# Admite también ejecutar el paso como módulo desde la carpeta del proyecto guiado.
if __package__ == "third_task":
    from first_task.main import agregar_nota, listar_notas
    from second_task.main import calcular_promedio, nota_maxima, nota_minima
else:
    from course_guided_project_ii_control.first_task.main import agregar_nota, listar_notas
    from course_guided_project_ii_control.second_task.main import (
        calcular_promedio, nota_maxima, nota_minima,
    )


def mostrar_menu():
    """Muestra el menu de opciones al usuario.

    Returns:
        str: opción elegida por el usuario.
    """
    # TODO: imprime las opciones del 1 al 5 y devuelve la opción leída con input()
    pass


def ejecutar_opcion(opcion, notas):
    """Ejecuta la opcion elegida por el usuario.

    Args:
        opcion (str): opcion elegida (1-5).
        notas (list): lista de notas global.

    Returns:
        bool: False al salir y True si el menú debe continuar.
    """
    # TODO: usa match/case (o if/elif) para manejar las 5 opciones.
    # 1: pide una nota por input() y agregala. 2: muestra la lista.
    # 3: muestra el promedio. 4: muestra max y min. 5: devuelve False.
    return False


def main():
    """Funcion principal del programa."""
    # TODO: muestra el menu en bucle, lee la opcion del usuario, ejecutala,
    # y termina solo cuando el usuario elija la opcion de salir
    pass


if __name__ == "__main__":
    main()
