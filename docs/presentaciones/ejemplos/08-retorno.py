def mostrar_encabezado():
    print("Reporte de la feria escolar")


def calcular_total(cantidad, precio):
    return cantidad * precio


encabezado = mostrar_encabezado()
total = calcular_total(3, 1.25)
print(encabezado, total + 1)
