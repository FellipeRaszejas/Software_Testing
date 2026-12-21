
caracteres = ["-", ".", " ", "/", "@"]
def validar_placa(placa):
    erros_empacotados = []

    # 1. Verifica se está vazia
    if placa.strip() == "":
        erros_empacotados.append("Placa vazia")

    # 2. Verifica o tamanho
    if len(placa) != 7:
        erros_empacotados.append("Placa deve ter 7 caracteres")

    # 3. Verifica caracteres proibidos
    if any(caracter in placa for caracter in caracteres):
        erros_empacotados.append("Placa contém caractere proibido")

    return erros_empacotados


# Entrada de dados
placa = input("Placa: ")
print(validar_placa(placa))