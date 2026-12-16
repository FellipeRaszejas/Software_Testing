preco = float(input("Digite o preço: "))
total = 0

while(preco != 0):
    total = total+preco
    print(f"A compra está em {total}")
    preco = float(input("Digite o preço: "))

print(F"VALOR FINAL: {total}")