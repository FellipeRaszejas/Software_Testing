# [1] Importa o módulo que já vem com o Python. Não precisa instalar
import json

# [2] Um dado Python comum: dict com str, int, float, bool, None e list
aluno = {
    "nome": "Ana",
    "idade": 20,
    "media": 8.5,
    "aprovado": True,
    "apelido": None,
    "notas": [7, 9, 10],
}

# [3] dumps = "dump string": transforma o objeto Python em TEXTO JSON
texto = json.dumps(aluno)

# [4] Repare na saída: True virou true, None virou null, e só há aspas duplas
print(texto)

# [5] O resultado é uma str, não um dict. Não dá mais para usar texto["nome"]
print(type(texto))

# Saída esperada:
# {"nome": "Ana", "idade": 20, "media": 8.5, "aprovado": true, "apelido": null, "notas": [7, 9, 10]}
# <class 'str'>
