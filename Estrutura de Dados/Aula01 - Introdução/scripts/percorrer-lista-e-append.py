carros = ["péjo", "fiate", "uno com escada"]

# Forma correta: guardar os itens que atendem à condição em uma nova lista
selecionados = []
for carro in carros:
    print(f"Item percorrido: {carro}")
    if "uno" in carro.lower():
        selecionados.append(carro)

print("Selecionados com append():", selecionados)

# Demonstração dos erros do código original
fiate = []
try:
    fiate(1)  # lista não é função
except TypeError as erro:
    print(f"TypeError: {erro}")

try:
    carros[2].append  # string não tem append
except AttributeError as erro:
    print(f"AttributeError: {erro}")
