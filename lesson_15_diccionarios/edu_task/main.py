def agregar_contacto(agenda, nombre, telefono):
    # TODO: guarda el teléfono asociado al nombre
    pass


def buscar_contacto(agenda, nombre):
    # TODO: implementa las funciones de la agenda (agregar, eliminar, listar)
    # TODO: consulta el nombre en la agenda
    return None


def eliminar_contacto(agenda, nombre):
    # TODO: elimina el contacto si existe e informa si hubo un cambio
    return False


def listar_contactos(agenda):
    # TODO: devuelve una lista de pares ordenados por nombre
    return []


if __name__ == "__main__":
    agenda = {}
    agregar_contacto(agenda, "Ana", "6000-1234")
    agregar_contacto(agenda, "Luis", "6000-5678")
    print(listar_contactos(agenda))
