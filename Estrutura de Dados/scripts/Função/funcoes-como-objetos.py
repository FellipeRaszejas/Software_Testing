# Funções são objetos de primeira classe: podem ser guardadas em variáveis e estruturas
def validar_positivo(valor):
    return valor > 0


def validar_nao_vazio(texto):
    return len(texto.strip()) > 0


# Guardando a função em uma variável
operacao = validar_positivo
print("Via variável (50):", operacao(50))

# Guardando funções em um dicionário de regras
regras_validacao = {
    "saldo": validar_positivo,
    "usuario": validar_nao_vazio,
}

print("Regra saldo (100):", regras_validacao["saldo"](100))
print("Regra usuario ('qa'):", regras_validacao["usuario"]("qa"))
