import json
from datetime import date

texto = '{"id": 7, "entrega": "2026-12-25"}'


# [1] object_hook recebe CADA dict lido do JSON e devolve o que deve ficar no lugar
def restaurar_datas(dicionario):
    if "entrega" in dicionario:
        # [2] O texto volta a ser date. É o caminho inverso do default
        dicionario["entrega"] = date.fromisoformat(dicionario["entrega"])
    return dicionario


pedido = json.loads(texto, object_hook=restaurar_datas)

print(pedido["entrega"], type(pedido["entrega"]))

# [3] Agora dá para fazer conta com a data
print((pedido["entrega"] - date(2026, 12, 21)).days, "dias até a entrega")

# Saída esperada:
# 2026-12-25 <class 'datetime.date'>
# 4 dias até a entrega
