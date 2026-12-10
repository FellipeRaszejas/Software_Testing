# switch case (while com break e continue)
opcao = -1

while opcao != 0:
    opcao = int(input("Informe um número: "))
    if(opcao == 1):
        print("Saindo do loop...")
        break
    elif(opcao == 2):
        continue
