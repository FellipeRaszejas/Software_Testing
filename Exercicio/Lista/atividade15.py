notas = [9.2, 9.8, 8.5, 9.8, 9.0]

notas.sort()
maior_nota = notas[-1]

contagem = notas.count(maior_nota)

if(contagem > 1):
    print(f"Bônus aplicado! A maior nota {maior_nota} se repetiu")
else:
    print("Sem bônus. A maior nota foi única.")