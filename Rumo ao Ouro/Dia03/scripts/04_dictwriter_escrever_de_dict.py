import csv

# [1] Grava em outro arquivo, para não apagar o names.csv usado pelo 03
with open("names_saida.csv", "w", newline="") as csvfile:
    # [2] fieldnames é OBRIGATÓRIO no DictWriter: define as colunas e a ordem
    fieldnames = ["first_name", "last_name"]
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

    # [3] writeheader escreve a linha do cabeçalho
    writer.writeheader()
    # [4] Cada dict vira uma linha, na ordem de fieldnames
    writer.writerow({"first_name": "Baked", "last_name": "Beans"})
    writer.writerow({"first_name": "Lovely", "last_name": "Spam"})
    writer.writerow({"first_name": "Wonderful", "last_name": "Spam"})

# [5] Lê o arquivo de volta para mostrar o que foi gravado
with open("names_saida.csv", newline="") as csvfile:
    print(csvfile.read())
