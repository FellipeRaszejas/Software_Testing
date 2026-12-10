saldo = 2000.0
saque = float(input("Digite o valor do saque: "))

if(saldo >= saque and saque > 0):
    print(f"{saque} reais sacado, seu saldo atual é de {saldo - saque} reais")
    print("Retire o seu cartão, e não esqueça o dinheiro :)")
elif(saque == 0):
    print("Você não pode sacar 0 reais, tente novamente com um valor maior que 0 :)")
else:
    print("Saldo insuficiente, tente novamente com um valor menor que o saldo :)")