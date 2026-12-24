notas = [
    [4.5, 4.0, 4.8],
    [3.9, 4.2, 4.6],
    [5.0, 4.7, 4.9],
]
print(notas[0][1])
notas[1][2] = 4.7
for fila in notas:
    print(round(sum(fila), 1))
