
caracteres = ["-", ".", " ", "/", "@"]

def validar_placa(placa):

    # 1. Verifica se está vazia
    if placa.strip() == "":
        raise ValueError("Placa vazia")

    # 2. Verifica o tamanho
    if len(placa) != 7:
        raise ValueError("Placa deve ter 7 caracteres")

    # 3. Verifica caracteres proibidos
    if any(caracter in placa for caracter in caracteres):
        raise ValueError("Placa contém caractere proibido")

    return placa


# Entrada de dados
placa = input("Placa: ")

try:
    try_placa = validar_placa(placa)
    print(f"Placa: {try_placa} é válida")

except ValueError as e:
    print(f"Cancela fechada: {e}")
