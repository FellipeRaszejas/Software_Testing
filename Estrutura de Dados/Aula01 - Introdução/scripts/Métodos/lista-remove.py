# remove(item): remove a primeira ocorrência do VALOR item (não o índice)
valores = [5, 0, 7]

valores.remove(0)  # procura o valor 0, e não o item da posição 0
print("Após remove(0):", valores)

# Valor inexistente gera ValueError
try:
    valores.remove(99)
except ValueError as erro:
    print(f"ValueError: {erro}")
