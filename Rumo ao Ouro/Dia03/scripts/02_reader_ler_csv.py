import csv

# [1] Lê o arquivo criado pelo 01. Rode o 01 antes
with open("eggs.csv", newline="") as csvfile:
    # [2] Os mesmos delimiter e quotechar da escrita, para o leitor entender o arquivo
    spamreader = csv.reader(csvfile, delimiter=" ", quotechar="|")
    # [3] Cada row é uma list de str
    for row in spamreader:
        print(", ".join(row))
