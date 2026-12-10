# Exercício: quais chamadas são válidas?
def cadastrar(nome, *, idade, cidade="São Paulo"):
    print(nome, idade, cidade)


# 1. Válida: idade é nomeada
cadastrar("Ana", idade=20)

# 2. Inválida: idade é posicional depois do *
try:
    cadastrar("Ana", 20)
except TypeError as erro:
    print("TypeError:", erro)

# 3. Válida: todos nomeados
cadastrar(nome="Ana", idade=20, cidade="Recife")
