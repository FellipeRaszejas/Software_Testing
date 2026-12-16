balsa = ["Carro A", "Carro B", "Carro C", "Carro D"]
embarque_ordenado = []

while(len(balsa) > 0):
    embarcando = balsa.pop(-1)
    embarque_ordenado.append(embarcando)
    
print(balsa)
print(embarque_ordenado)