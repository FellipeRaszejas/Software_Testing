# [1] Módulo da biblioteca padrão: não precisa instalar
import csv

# [2] "w" escreve o arquivo do zero. newline="" evita linhas em branco extras no Windows
with open("eggs.csv", "w", newline="") as csvfile:
    # [3] writer: cada lista vira uma linha. Separador espaço e aspas trocadas por |
    spamwriter = csv.writer(csvfile, delimiter=" ", quotechar="|", quoting=csv.QUOTE_MINIMAL)
    # [4] "Baked Beans" tem espaço, igual ao separador: por isso ganha | em volta
    spamwriter.writerow(["Spam"] * 5 + ["Baked Beans"])
    spamwriter.writerow(["Spam", "Lovely Spam", "Wonderful Spam"])

print("eggs.csv criado")
