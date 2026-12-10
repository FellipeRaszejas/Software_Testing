# sort(key=..., reverse=...): ordena a própria lista no lugar e retorna None
tempos = [180, 45, 120, 90]

resultado = tempos.sort()
print("Retorno de sort():", resultado)
print("Lista após sort():", tempos)

tempos.sort(reverse=True)
print("Após sort(reverse=True):", tempos)

# key= define um critério de ordenação, sem diferenciar maiúsculas
palavras = ["banana", "Abacaxi", "uva"]
palavras.sort(key=str.lower)
print("Após sort(key=str.lower):", palavras)

# Misturar tipos incomparáveis gera TypeError
misturados = [1, "a"]
try:
    misturados.sort()
except TypeError as erro:
    print(f"TypeError: {erro}")
