fila = ["Ana", "Carlos", "Beatriz"]

try:
    indice = int(input("Escolha um indice: "))
    print(fila[indice])
except IndexError:
    print( "Posição não existe")
except Exception as erro:
    print(f"ERRO INTERNO INESPERADO: {erro}")