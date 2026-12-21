import json

produto = {"nome": "Café", "preço": 12.5, "categorias": ["bebida", "quente"]}

# [1] Padrão: tudo em uma linha, e acentos viram códigos \u
print(json.dumps(produto))

# [2] ensure_ascii=False: mantém os acentos como estão
print(json.dumps(produto, ensure_ascii=False))

# [3] indent=4: quebra linhas e recua 4 espaços por nível, para pessoas lerem
print(json.dumps(produto, ensure_ascii=False, indent=4))

# [4] sort_keys=True: ordena as chaves. Útil para comparar dois JSON
print(json.dumps(produto, ensure_ascii=False, sort_keys=True))

# [5] separators=(",", ":"): tira os espaços. O menor texto possível
print(json.dumps(produto, ensure_ascii=False, separators=(",", ":")))

# Saída esperada:
# {"nome": "Caf\u00e9", "pre\u00e7o": 12.5, "categorias": ["bebida", "quente"]}
# {"nome": "Café", "preço": 12.5, "categorias": ["bebida", "quente"]}
# {
#     "nome": "Café",
#     "preço": 12.5,
#     "categorias": [
#         "bebida",
#         "quente"
#     ]
# }
# {"categorias": ["bebida", "quente"], "nome": "Café", "preço": 12.5}
# {"nome":"Café","preço":12.5,"categorias":["bebida","quente"]}
