jogos = int(input("Jogos: "))
total = 0
jogo = 0
goleada =0
while (jogo < jogos):
    gol = int(input(f"Gols nessa partidada: "))
    total = gol + total
    jogo += 1
    while(gol >= 3):
        goleada += 1
        break;
print(f"\nEm {jogo} jogos foram marcados {total} gols.")
print(f"A seleção teve {goleada} jogos de goleada.")