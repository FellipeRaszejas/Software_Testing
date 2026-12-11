
nome = input("Digite seu nome: ")
grande = nome.upper()
idade = int(input("Digite sua idade: "))
peso = float(input("Digite seu peso: "))

idade_dias = float(idade*365)
peso_marciana = float((peso*(0.378*100))/100)


print(f"    Olá, meu nome é {grande} | eu tenho aproximadamente {idade_dias} dias de vida | e em marte peso {peso_marciana:.2f} Kg")

