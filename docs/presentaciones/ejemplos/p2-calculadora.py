def promedio(notas):
    if not notas:
        return None
    return sum(notas) / len(notas)


notas = [80, 90, 100]
print(promedio(notas))
