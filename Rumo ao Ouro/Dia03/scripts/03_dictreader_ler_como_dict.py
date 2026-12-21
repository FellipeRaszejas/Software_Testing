import csv

# [1] names.csv já vem pronto na pasta, com o cabeçalho na primeira linha
with open("names.csv", newline="") as csvfile:
    # [2] Sem fieldnames: a primeira linha vira as chaves e não aparece nos resultados
    reader = csv.DictReader(csvfile)
    for row in reader:
        # [3] Acesso pelo NOME da coluna, e não pela posição
        print(row["first_name"], row["last_name"])

# [4] Depois do with, row guarda a última linha lida
print(row)
