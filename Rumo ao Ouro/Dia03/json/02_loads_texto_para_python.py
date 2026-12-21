import json

# [1] Um texto JSON, como o body que uma API devolve
resposta = '{"files": [{"id": 1, "name": "foto.png"}], "total": 1}'

# [2] loads = "load string": transforma o TEXTO JSON em objeto Python
dados = json.loads(resposta)

# [3] Agora é um dict: dá para entrar nas chaves
print(type(dados))
print(dados["total"])

# [4] Navegação em camadas: dict -> list -> dict
primeiro = dados["files"][0]
print(primeiro["name"])

# [5] Ida e volta: dumps e loads são operações inversas
print(json.loads(json.dumps(dados)) == dados)

# Saída esperada:
# <class 'dict'>
# 1
# foto.png
# True
