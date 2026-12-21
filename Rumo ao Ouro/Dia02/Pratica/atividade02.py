from atividade01 import validar_nome_pasta

nomes = ["Document",  "photos_2024", "", "   ", "a/b", "relatorio?.txt", "x" * 255, "x" * 254
]

total_certos = 0
total_erros = 0

print(f"{'Nome':<25} | Resultado")
print("-" * 65)

for nome in nomes:
    nome_exibido = nome if len(nome) <= 20 else nome[:20] + "..."

    try:
        validar_nome_pasta(nome)
        print(f"{nome_exibido:<25} | Certo")
        total_certos += 1

    except ValueError as erro:
        print(f"{nome_exibido:<25} | ERRO: {erro}")
        total_erros += 1

print("-" * 65)
print(f"Total Certos: {total_certos}")
print(f"Total com erro: {total_erros}")