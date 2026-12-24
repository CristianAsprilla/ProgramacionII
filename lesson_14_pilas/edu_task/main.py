class Pila:
    def __init__(self):
        self.elementos = []

    def apilar(self, elemento):
        # TODO: agrega un elemento a la cima
        pass

    def desapilar(self):
        # TODO: retira y devuelve la cima si hay elementos
        return None

    def cima(self):
        # TODO: devuelve la cima si hay elementos
        return None

    def esta_vacia(self):
        # TODO: comprueba si la pila está vacía
        return True


def parentesis_balanceados(expresion):
    # TODO: usa Pila para verificar los pares de símbolos
    return False


if __name__ == "__main__":
    print(parentesis_balanceados("a * (b + [c - d])"))
    print(parentesis_balanceados("([)]"))
