# Comparando argumentos posicionais, nomeados e exclusivamente nomeados
def exemplo1(nome, idade):
    print(nome, idade)


def exemplo2(nome, idade):
    print(nome, idade)


def exemplo3(*, nome, idade):
    print(nome, idade)


exemplo1("Fellipe", 28)                # posicional
exemplo2(nome="Fellipe", idade=28)     # nomeado (também aceita posicional)
exemplo3(nome="Fellipe", idade=28)     # exclusivamente nomeado
