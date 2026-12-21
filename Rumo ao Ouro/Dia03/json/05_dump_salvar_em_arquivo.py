import json
from pathlib import Path

# [1] O arquivo fica na mesma pasta deste script, de onde quer que ele rode
caminho = Path(__file__).parent / "tarefas.json"

tarefas = [
    {"id": 1, "titulo": "Estudar JSON", "feita": False},
    {"id": 2, "titulo": "Treinar pytest", "feita": True},
]

# [2] "w" = escrever (apaga o que havia). encoding="utf-8" garante os acentos
with open(caminho, "w", encoding="utf-8") as arquivo:
    # [3] dump SEM "s": escreve direto no arquivo, em vez de devolver texto
    json.dump(tarefas, arquivo, ensure_ascii=False, indent=2)

print("Salvo em", caminho.name)

# Confira: o arquivo tarefas.json aparece na pasta, com o JSON formatado

# Saída esperada:
# Salvo em tarefas.json
