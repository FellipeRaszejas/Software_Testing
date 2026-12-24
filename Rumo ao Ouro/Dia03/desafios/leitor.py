"""Desafio 3.1: leitura dos dados de teste em CSV e JSON."""
import csv
import json
from pathlib import Path

# [1] Pasta "data" ao lado deste arquivo. Funciona de qualquer pasta de onde se rode
PASTA_DADOS = Path(__file__).parent / "data"


def load_csv(nome_arquivo):
    """Lê data/csv/<nome_arquivo> e devolve uma lista de dicts, um por linha."""
    # [2] newline="" deixa o csv cuidar das quebras de linha
    #     encoding="utf-8" lê certo o "ó" de "Relatório"
    with open(PASTA_DADOS / "csv" / nome_arquivo, newline="", encoding="utf-8") as arquivo:
        # [3] A primeira linha vira as chaves. Todo valor chega como str
        return list(csv.DictReader(arquivo))


def load_json(nome_arquivo):
    """Lê data/json/<nome_arquivo> e devolve o conteúdo já convertido para Python."""
    with open(PASTA_DADOS / "json" / nome_arquivo, encoding="utf-8") as arquivo:
        # [4] load sem "s": lê do arquivo. true vira True, e os números já vêm como int
        return json.load(arquivo)


# [5] Só roda executando este arquivo. Importado por um teste, não imprime nada
if __name__ == "__main__":
    print("CSV:")
    for linha in load_csv("nomes_pasta.csv"):
        print(linha)

    print("\nJSON:")
    for caso in load_json("cotas.json"):
        print(caso)
