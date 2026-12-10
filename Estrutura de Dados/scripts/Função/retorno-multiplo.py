# Retorno múltiplo: a função devolve uma tupla (antecessor, sucessor)
def retorna_antecessor_e_sucessor(n):
    antecessor = n - 1
    sucessor = n + 1
    return antecessor, sucessor


numero_base = 10
ant, suc = retorna_antecessor_e_sucessor(numero_base)
print(f"Antecessor e sucessor de {numero_base}: ({ant}, {suc})")

# Também é possível acessar por índice
resultado = retorna_antecessor_e_sucessor(numero_base)
print("Pelo índice:", resultado[0], resultado[1])
