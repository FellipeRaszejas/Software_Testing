import json
from datetime import date

pedido = {"id": 7, "entrega": date(2026, 12, 25)}

# [1] date não existe em JSON. Sem ajuda, o dumps lança TypeError
try:
    json.dumps(pedido)
except TypeError as erro:
    print("ERRO:", erro)


# [2] default recebe cada objeto que o JSON não conhece e devolve algo que ele conhece
def converter(objeto):
    if isinstance(objeto, date):
        # [3] Data vira texto no formato padrão AAAA-MM-DD
        return objeto.isoformat()
    # [4] Qualquer outro tipo desconhecido continua sendo erro
    raise TypeError(f"Tipo não suportado: {type(objeto).__name__}")


# [5] Passa a FUNÇÃO, sem parênteses: quem chama é o json
print(json.dumps(pedido, default=converter))

# Saída esperada:
# ERRO: Object of type date is not JSON serializable
# {"id": 7, "entrega": "2026-12-25"}
