#Teve uso de IA
#Aplicado dicionario, aritmetrico, strings, assoativo
valor = int(input("Digite o valor das fichas: "))
#Utilização de (nesse caso: strings) chaves {} e quantidade de valores == Dicionario
fichas = {"50": 0, "20": 0, "5": 0, "2": 0, "1": 0}
if (valor < 0):
    print("Valor inválido, digite um valor positivo")
else:
    #Percorro por cada valor dentro de letras (dicionario nesse caso)
    for letra in fichas:
            #adicionando em letras, no campo atual da repetição, o valor atual divido pelo valor da letra
            fichas[letra] = valor // int(letra)
            #O valor da letra será o restante do valor da letra
            valor = valor % int(letra)
            #adicionando um novo valor ao dicionario, caso a chave exista, o valor é atualizado
      
print(f"Quantidade de fichas de 50: {fichas['50']}, 20: {fichas['20']}, 5: {fichas['5']}, 2: {fichas['2']}, 1: {fichas['1']}")
