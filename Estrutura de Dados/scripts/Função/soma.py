
numeros = float(input("Digite um número: "))
numero = float(input("Digite outro número: "))
def calcular_total(numeros, numero):
    return numeros+numero

def retorna_antecessor_E_sucessor(n):
    antecessor = n - 1
    sucessor = n + 1
    return antecessor, sucessor


total = calcular_total(numeros, numero)
print("Soma:", total)
print(retorna_antecessor_E_sucessor(numeros)) #(9, 11)