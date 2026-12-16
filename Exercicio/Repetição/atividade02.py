nota = float(input("Digite a nota: "))

while(nota < 0 or nota > 10):
    print("Erro: Nota Invalida")
    nota = float(input("Digite a nota novamente: "))

print("Nota salva com sucesso!")