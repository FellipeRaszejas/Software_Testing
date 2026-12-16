notas_candidatos = [6.5, 8.0, 5.5, 9.5, 7.0, 10.0, 5.0]
aprovados = []
for pessoa in notas_candidatos:
    if(pessoa >= 7.0):
        aprovados.append(pessoa)
aprovados.sort()
print(aprovados)
print(len(aprovados))