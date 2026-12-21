import json

# [1] Cada tipo Python vira um tipo JSON ao ir, e volta ao vir
original = {
    "texto": "oi",
    "inteiro": 1,
    "real": 1.5,
    "verdadeiro": True,
    "nada": None,
    "lista": [1, 2],
    "tupla": (1, 2),
    10: "chave numérica",
}

texto = json.dumps(original)
# [5] Sem ensure_ascii=False, o "é" sai como \u00e9. O 04 mostra como mudar
print(texto)

volta = json.loads(texto)

# [2] Armadilha 1: JSON não tem tupla. Ela vai como array e volta como list
print(type(volta["tupla"]))

# [3] Armadilha 2: chave de objeto JSON é sempre texto. O 10 voltou como "10"
print(list(volta.keys())[-1], type(list(volta.keys())[-1]))

# [4] Por isso a ida e volta NÃO devolve o mesmo dict aqui
print(volta == original)

# Saída esperada:
# {"texto": "oi", "inteiro": 1, "real": 1.5, "verdadeiro": true, "nada": null, "lista": [1, 2], "tupla": [1, 2], "10": "chave num\u00e9rica"}
# <class 'list'>
# 10 <class 'str'>
# False
