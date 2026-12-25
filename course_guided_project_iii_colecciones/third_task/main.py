"""Paso 3: pila para deshacer (undo)."""


def apilar_operacion(pila, operacion):
    """Apila una operacion en la pila de undo.

    Args:
        pila (list): pila de operaciones.
        operacion (dict): operacion a apilar.
    """
    # TODO: usa append() para agregar la operacion a la pila
    pass


def deshacer(catalogo, pila):
    """Revierte la última operación y devuelve un mensaje o None.

    Args:
        catalogo (dict): catalogo de productos.
        pila (list): pila de operaciones.
    """
    # TODO: si la pila esta vacia, retorna None.
    # Si no, saca la ultima operacion (pop) y reviertela en el catalogo.
    # Si fue "agregar", elimina el producto.
    # Si fue "actualizar", resta el delta que se había aplicado al stock.
    return None


if __name__ == "__main__":
    pila = []
    cat = {"Cuaderno": {"precio": 1.50, "stock": 10}}
    apilar_operacion(pila, {"tipo": "agregar", "nombre": "Cuaderno"})
    print(deshacer(cat, pila))
