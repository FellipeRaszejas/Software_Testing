# index(item[, start[, end]]): retorna a posição da primeira ocorrência de item
casos = ["CT01", "CT02", "CT01"]

print("index('CT01'):", casos.index("CT01"))
print("index('CT02'):", casos.index("CT02"))

# A busca pode começar em uma posição informada
print("index('CT01', 1):", casos.index("CT01", 1))

# Item inexistente gera ValueError
try:
    casos.index("CT99")
except ValueError as erro:
    print(f"ValueError: {erro}")
