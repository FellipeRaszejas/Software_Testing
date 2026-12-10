# join(), items(), title() e list comprehension, usados para formatar metadados
def formatar_metadados(**kwargs):
    linhas = [f"{chave.title()}: {valor}" for chave, valor in kwargs.items()]
    return "\n".join(linhas)


# join(): une textos com um separador
frases = ["Olá", "Estou aprendendo Python", "Tudo bem?"]
print("\n".join(frases))

# items(): percorre pares chave e valor de um dicionário
pessoa = {"nome": "Fellipe", "profissao": "Programador"}
print(pessoa.items())

# title(): primeira letra de cada palavra em maiúscula
print("categoria".title())

# Metadados formatados com list comprehension
print(formatar_metadados(autor="Python", categoria="Programação", idioma="Inglês"))
