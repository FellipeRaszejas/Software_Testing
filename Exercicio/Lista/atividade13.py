estoque_arroz = [15, 4, 22, 2, 18, 5]
alerta_reposicao = []
for arroz in estoque_arroz:
    if(arroz < 6 ):
        alerta_reposicao.append(arroz)
        
alerta_reposicao.sort()
print(alerta_reposicao)
print(len(alerta_reposicao))