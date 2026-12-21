import json

# [1] Cinco textos: só o primeiro é JSON válido
textos = [
    '{"nome": "Ana"}',
    "{'nome': 'Ana'}",
    '{"nome": "Ana",}',
    '{"ativo": True}',
    "",
]

for texto in textos:
    # [2] O try fica DENTRO do for: um texto ruim não para os outros
    try:
        dados = json.loads(texto)
        print("OK:", dados)
    # [3] JSONDecodeError é filho de ValueError. O except mais específico vem antes
    except json.JSONDecodeError as erro:
        # [4] O erro diz o motivo, a linha e a coluna exatas
        print(f"ERRO: {erro.msg} (linha {erro.lineno}, coluna {erro.colno})")

# Saída esperada:
# OK: {'nome': 'Ana'}
# ERRO: Expecting property name enclosed in double quotes (linha 1, coluna 2)
# ERRO: Expecting property name enclosed in double quotes (linha 1, coluna 16)
# ERRO: Expecting value (linha 1, coluna 11)
# ERRO: Expecting value (linha 1, coluna 1)
