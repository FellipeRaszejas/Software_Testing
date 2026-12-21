import csv

# [1] Linha 1 com campos a mais. Linha 2 com campos a menos
with open("campos_irregulares.csv", newline="") as csvfile:
    # [2] restkey: nome da chave que guarda o que sobra. restval: valor do que falta
    reader = csv.DictReader(csvfile, restkey="sobras", restval="SEM VALOR")
    for row in reader:
        print(row)

# [3] DictWriter com chave fora de fieldnames: o padrão extrasaction="raise" lança ValueError
with open("saida_extras.csv", "w", newline="") as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=["nome"])
    try:
        writer.writerow({"nome": "Ana", "idade": 20})
    except ValueError as erro:
        print("ERRO:", erro)

    # [4] extrasaction="ignore": a chave a mais é descartada sem erro
    writer = csv.DictWriter(csvfile, fieldnames=["nome"], extrasaction="ignore")
    writer.writerow({"nome": "Ana", "idade": 20})
    print("Com ignore: gravou só o nome")
