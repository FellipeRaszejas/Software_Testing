try:
    choco = int(input("Total de chocolates: "))
    pessoas = int(input("Pessoas que irão dividir "))
    divisao = choco/pessoas
    print(f"{pessoas} irão dividir ficando {divisao} pedaços para cada")
except ValueError:
    print("Digite um número inteiros nos campos a serem preenchidos")
except ZeroDivisionError:
    print("Não foi possível realizar o calculado não há como dividir por zero")
    