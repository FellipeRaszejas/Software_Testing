# Caminhos de `renomear_arquivo`

A função tem **5 saídas**: 2 `raise` e 3 `return`. Cada linha da tabela é um caminho, e cada caminho tem um teste em `test_renomear.py`.

Pasta usada nos exemplos: `["file.txt", "LEIAME"]`.

| # | Condição | Entrada (`novo_nome`) | Saída esperada |
|---|---|---|---|
| 1 | Nome vazio ou só com espaços | `"   "` | `ValueError`: `File name cannot be empty` |
| 2 | Tem caractere de `ILEGAIS` | `"foto@casa.txt"` | `ValueError`: `File name contains illegal characters` |
| 3 | Já existe na pasta **e** tem extensão | `"file.txt"` | `"file (1).txt"` |
| 4 | Já existe na pasta **e não** tem extensão | `"LEIAME"` | `"LEIAME (1)"` |
| 5 | Não existe na pasta | `"relatorio.txt"` | `"relatorio.txt"` |
