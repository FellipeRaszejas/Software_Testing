# pop([indice]): remove e devolve o elemento do índice (o último, sem argumento)
casos = ["CT01", "CT02", "CT03"]

ultimo = casos.pop()
print(f"pop() devolveu '{ultimo}' -> lista agora:", casos)

primeiro = casos.pop(0)
print(f"pop(0) devolveu '{primeiro}' -> lista agora:", casos)

# Lista vazia ou índice inválido geram IndexError
vazia = []
try:
    vazia.pop()
except IndexError as erro:
    print(f"IndexError: {erro}")
