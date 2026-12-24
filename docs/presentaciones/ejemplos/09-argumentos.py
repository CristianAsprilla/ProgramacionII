def aumentar(numero):
    numero += 1
    return numero


def registrar(asistencia, nombre):
    asistencia.append(nombre)


total = 3
asistencia = ["Ana"]
print(total, aumentar(total))
registrar(asistencia, "Luis")
print(asistencia)
