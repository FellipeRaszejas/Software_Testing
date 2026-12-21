import json
from pathlib import Path

# [1] Lê o arquivo criado pelo 05. Rode o 05 antes
caminho = Path(__file__).parent / "tarefas.json"

# [2] "r" = ler. Mesmo encoding da escrita
with open(caminho, "r", encoding="utf-8") as arquivo:
    # [3] load SEM "s": lê do arquivo e já devolve objeto Python
    tarefas = json.load(arquivo)

# [4] Agora é uma list de dicts: dá para percorrer com for
pendentes = 0
for tarefa in tarefas:
    if not tarefa["feita"]:
        pendentes += 1
        print("Pendente:", tarefa["titulo"])

print("Total pendente:", pendentes)

# Saída esperada:
# Pendente: Estudar JSON
# Total pendente: 1
