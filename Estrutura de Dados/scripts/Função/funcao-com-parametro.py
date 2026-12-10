# Função com parâmetro: exige um valor na chamada
def exibir_mensagem_parametro(nome):
    print(f"Olá {nome}, seja bem-vindo(a) ao curso de Python!")


def calcular_total(a, b):
    return a + b


exibir_mensagem_parametro("Fellipe")
print("Soma (10 + 5):", calcular_total(10, 5))
