from pathlib import Path

caminho = Path(r"C:\Users\WebTecnologia\Desktop\Treinamento_Software_Testing\Exercicio\Manipulando Arquivos\cardapio.txt")

arquivo = caminho.open("r", encoding="utf-8")


# assert arquivo.closed