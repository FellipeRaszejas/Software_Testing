# Combinando *args e **kwargs em uma função que organiza e imprime um poema
def exibir_poema(data_extenso, *args, **kwargs):
    # Junta todas as frases em um único texto
    texto = "\n".join(args)

    # Organiza os metadados
    meta_dados = "\n".join(
        
            # frases = ["Olá", "Estou aprendendo Python", "Tudo bem?"]
            # texto = "\n".join(frases)
            # print(texto)
            # Resultado:

            # Olá
            # Estou aprendendo Python
            # Tudo bem?

        [f"{chave.title()}: {valor}" for chave, valor in kwargs.items()]
    )

    # Monta a mensagem final
    mensagem = f"{data_extenso}\n\n{texto}\n\n{meta_dados}"
    print(mensagem)


exibir_poema(
    "Zen of Python",
    "Beautiful is better than ugly.",
    "Explicit is better than implicit.",
    "Simple is better than complex.",
    "Complex is better than complicated.",
    "Flat is better than nested.",
    "Sparse is better than dense.",
    "Readability counts.",
    "Special cases aren't special enough to break the rules.",
    "Although practicality beats purity.",
    "Errors should never pass silently.",
    "Unless explicitly silenced.",
    "In the face of ambiguity, refuse the temptation to guess.",
    "There should be one-- and preferably only one --obvious way to do it.",
    "Although that way may not be obvious at first unless you're Dutch.",
    "Now is better than never.",
    "Although never is often better than *right* now.",
    autor="Python",
    categoria="Programação",
    idioma="Inglês",
)
