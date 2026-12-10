# reverse(): inverte a própria lista no lugar e retorna None
casos = ["CT01", "CT02", "CT03"]

resultado = casos.reverse()
print("Retorno de reverse():", resultado)
print("Lista após reverse():", casos)

# Comparação: o fatiamento cria outra lista e não altera a original
casos = ["CT01", "CT02", "CT03"]
invertida = casos[::-1]
print("Original com [::-1]:", casos)
print("Nova lista com [::-1]:", invertida)
