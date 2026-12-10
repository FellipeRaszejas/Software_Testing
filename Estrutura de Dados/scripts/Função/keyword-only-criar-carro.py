# Keyword-only: o * isolado obriga os parâmetros seguintes a serem nomeados
def criar_carro(*, modelo, ano, placa, marca, motor, combustivel):
    print(modelo, ano, placa, marca, motor, combustivel)


# Válido: todos os argumentos são nomeados
criar_carro(
    modelo="Palio",
    ano=1999,
    placa="ABC-1234",
    marca="Fiat",
    motor="1.0",
    combustivel="Gasolina",
)

# Inválido: argumentos posicionais não são aceitos
try:
    criar_carro("Palio", 1999, "ABC-1234", marca="Fiat", motor="1.0", combustivel="Gasolina")
except TypeError as erro:
    print("TypeError:", erro)
