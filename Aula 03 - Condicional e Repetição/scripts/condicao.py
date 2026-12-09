

#Funcionamento do If/Else
saldo = 2000.0
saque = float(input("Digite o valor do saque: "))

if(saldo >= saque and saque > 0):
    print(f"{saque} reais sacado, seu saldo atual é de {saldo - saque} reais")
    print("Retire o seu cartão, e não esqueça o dinheiro :)")
elif(saque == 0):
    print("Você não pode sacar 0 reais, tente novamente com um valor maior que 0 :)")
else:
    print("Saldo insuficiente, tente novamente com um valor menor que o saldo :)")

    #If dentro de If
saldo = 2000000.0
saque = float(input("Digite o valor do saque: "))
if(saldo >= saque and saque > 0):
    print(f"{saque} reais sacado, seu saldo atual é de {saldo - saque} reais")
    print("Retire o seu cartão, e não esqueça o dinheiro :)")
    if(saque > 1000):
        print("Você sacou mais de 1000 reais, por favor, dirija-se ao caixa para pegar o seu dinheiro :)")
else:
    print("Saldo insuficiente, tente novamente com um valor menor que o saldo :)")


    status = "Sucesso" if (saldo >= saque and saque > 0) else "Falha"
    print(f"Status da operação: {status}")