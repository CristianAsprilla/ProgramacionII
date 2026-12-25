def promedio_propuesto(notas):
    return sum(notas) / len(notas)


for notas in ([4, 2], []):
    try:
        print(promedio_propuesto(notas))
    except ZeroDivisionError:
        print("Error: division entre cero")
