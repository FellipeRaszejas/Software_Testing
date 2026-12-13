# Iterável x iterador: como permitir percorrer a mesma coleção várias vezes.
# Marcadores de tema nos comentários:
#   [1] iterável: tem __iter__ que devolve um iterador NOVO a cada chamada
#   [2] iterador: guarda a posição e tem __next__
#   [3] tipos nativos seguem a mesma regra (list é iterável, iter(list) é iterador)


# [2] Iterador: sabe onde parou
class IteradorTurma:
    def __init__(self, alunos):
        self._alunos = alunos
        self._posicao = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._posicao >= len(self._alunos):
            raise StopIteration
        aluno = self._alunos[self._posicao]
        self._posicao += 1
        return aluno


# [1] Iterável: guarda os dados e fabrica um iterador novo a cada for
class Turma:
    def __init__(self, *alunos):
        self._alunos = alunos  # tupla com os nomes

    def __iter__(self):
        return IteradorTurma(self._alunos)  # sempre começa da posição 0


# ---------------------------- Uso ----------------------------

turma = Turma("Fellipe", "Julio", "Carlos", "Samuel")
print("Chamada 1:", ", ".join(turma))
print("Chamada 2:", ", ".join(turma))

# --------------------------- Testes --------------------------

# [1] O iterável pode ser percorrido quantas vezes quiser
assert list(turma) == list(turma) == ["Fellipe", "Julio", "Carlos", "Samuel"]

# [1] Cada iter() cria um iterador independente
it_a, it_b = iter(turma), iter(turma)
assert it_a is not it_b
assert next(it_a) == "Fellipe"
assert next(it_a) == "Julio"
assert next(it_b) == "Fellipe"  # it_b não foi afetado por it_a

# [1] Laços aninhados funcionam (cada for pede seu próprio iterador)
pares = [(a, b) for a in turma for b in turma if a < b]
assert len(pares) == 6  # combinações de 4 alunos, 2 a 2

# [1] O iterável NÃO tem __next__; o iterador tem
assert not hasattr(turma, "__next__")
assert hasattr(iter(turma), "__next__")

# [3] Tipos nativos: list é iterável; iter(list) é iterador
lista = [10, 20]
assert not hasattr(lista, "__next__")
it_lista = iter(lista)
assert iter(it_lista) is it_lista  # iterador devolve a si mesmo
assert list(it_lista) == [10, 20]
assert list(it_lista) == []  # esgotou
assert list(lista) == [10, 20]  # a lista continua inteira

print("Todos os asserts passaram.")
