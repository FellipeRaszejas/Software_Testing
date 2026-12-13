# Iterador próprio: percorre uma sequência de nomes, um valor por vez.
# Marcadores de tema nos comentários:
#   [1] protocolo de iterador: __iter__ e __next__
#   [2] StopIteration: o sinal de "acabou"
#   [3] o que o for faz por baixo (iter + next)
#   [4] iterador se esgota: só pode ser percorrido uma vez
# Rode: python iterador-nomes.py


class MeuIterador:
    def __init__(self, nomes):
        self.nomes = nomes  # sequência a percorrer
        self.posicao = 0  # estado: onde o iterador está

    # [1] __iter__ devolve o próprio iterador (é o que o for pede primeiro)
    def __iter__(self):
        return self

    # [1] __next__ entrega o PRÓXIMO valor e avança a posição
    def __next__(self):
        # [2] Sem mais valores: lança StopIteration (o for entende e para, sem erro)
        if self.posicao >= len(self.nomes):
            raise StopIteration
        nome = self.nomes[self.posicao]
        self.posicao += 1
        return nome.title()  # transforma o valor na entrega: "fellipe" -> "Fellipe"


nomes = ("fellipe", "julio", "carlos", "samuel")

# ---------------------------- Uso ----------------------------

# O for recebe uma INSTÂNCIA: MeuIterador(nomes), e não a classe MeuIterador
for nome in MeuIterador(nomes):
    print(nome)

# --------------------------- Testes --------------------------

# [1] list() também consome o iterador inteiro
assert list(MeuIterador(nomes)) == ["Fellipe", "Julio", "Carlos", "Samuel"]

# [3] O for por baixo: iter() uma vez, depois next() até StopIteration
iterador = iter(MeuIterador(nomes))  # chama __iter__
assert next(iterador) == "Fellipe"  # chama __next__
assert next(iterador) == "Julio"
assert next(iterador) == "Carlos"
assert next(iterador) == "Samuel"

# [2] Depois do último valor, next() lança StopIteration
try:
    next(iterador)
    raise AssertionError("deveria ter lançado StopIteration")
except StopIteration:
    pass

# [3] next() com valor padrão: em vez de lançar, devolve o padrão
assert next(iterador, "fim") == "fim"

# [4] Iterador esgotado: a segunda passada não entrega nada
iterador_unico = MeuIterador(nomes)
assert len(list(iterador_unico)) == 4
assert list(iterador_unico) == []  # vazio: a posição ficou no fim

# Sequência vazia: o for simplesmente não executa nenhuma vez
assert list(MeuIterador(())) == []

# [1] Erro comum: passar a CLASSE para o for, em vez de uma instância
try:
    for _ in MeuIterador:
        pass
    raise AssertionError("deveria ter lançado TypeError")
except TypeError:
    pass

print("Todos os asserts passaram.")
