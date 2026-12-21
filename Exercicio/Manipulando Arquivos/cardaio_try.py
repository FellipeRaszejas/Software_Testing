from pathlib import Path

caminho = Path(__file__).parent / "cardapio.txt"

# [1] try de FORA: protege a abertura do arquivo.
#     Sem arquivo não há o que ler, então o programa avisa e termina.
try:
    with open(caminho, "r", encoding="utf-8") as arquivo:

        # enumerate entrega (número, linha). start=1: a contagem começa em 1.
        for numero, linha in enumerate(arquivo, start=1):

            # [2] try de DENTRO do for: protege uma linha por vez.
            #     Só ficam aqui os dois comandos que podem lançar ValueError.
            try:
                produto, preco = linha.strip().split(">")  # não veio 2 valores
                preco = float(preco.strip())               # preço não é número
            except ValueError as erro:
                print(f"Linha {numero} ignorada: {linha.strip()!r} ({erro})")
                continue  # [2] pula para a próxima linha do arquivo

            # Só chega aqui se a linha for válida.
            if preco > 30:
                classificacao = "ALTO"
            elif preco >= 10:
                classificacao = "MÉDIO"
            else:
                classificacao = "BAIXO"

            print(f"{produto.strip()} - R$ {preco:.2f} - {classificacao}")

# [1] Só é executado se o cardapio.txt não existir.
except FileNotFoundError:
    print(f"Arquivo não encontrado: {caminho}")