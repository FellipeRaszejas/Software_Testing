texto = input("Digite um texto: ")
Vogais = "AEIOU"

#interavel
for letra in texto:
    if letra.upper() in Vogais:
        print(f"{letra} é uma vogal")
    else:
        print(f"{letra} não é uma vogal")


    #range
        for numero in range(0, 51, 5):
            print(numero, end= "")


    #while
    opcao = -1

while opcao != 0:
    opcao = int(input("[1] Sacar \n[2] Extrato \n[0] Sair \n: "))

    if opcao == 1:
        print("Sacando...")

    elif opcao == 2:
        print("Exibindo o extrato...")

#switch case


opcao = -1

while opcao != 0:
    opcao = int(input("Informe um número: "))
    if(opcao == 1):
        break
        print("Saindo do loop...")
    elif(opcao == 2):
        continue