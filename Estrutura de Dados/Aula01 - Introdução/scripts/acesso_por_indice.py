carro = ["Ferrari", "F8", 4200000, 2020, 2900, "São Paulo", True]

# Índices positivos: começam em 0
print("carro[0]  ->", carro[0])
print("carro[5]  ->", carro[5])

# Índices negativos: contam de trás para frente
print("carro[-1] ->", carro[-1])
print("carro[-3] ->", carro[-3])

# Acesso fora do limite gera IndexError
try:
    print(carro[9])
except IndexError as erro:
    print(f"carro[9] falhou como esperado -> IndexError: {erro}")
