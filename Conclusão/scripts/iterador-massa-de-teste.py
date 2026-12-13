# Iterador que GERA massa de teste sob demanda, sem guardar tudo na memória.
# Marcadores de tema nos comentários:
#   [1] avaliação preguiçosa (lazy): o valor é criado só quando pedido
#   [2] comparação de memória: lista pronta x iterador
#   [3] iterador infinito: limite definido por quem consome
import itertools
import sys


class UsuariosDeTeste:
    """Gera usuários fictícios: {"login": "usuario_0001", "idade": 18..80}."""

    def __init__(self, quantidade=None):
        self.quantidade = quantidade  # None = infinito  [3]
        self.gerados = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.quantidade is not None and self.gerados >= self.quantidade:
            raise StopIteration
        self.gerados += 1
        # [1] O dicionário só passa a existir agora, na hora do next()
        return {
            "login": f"usuario_{self.gerados:04d}",
            "idade": 18 + (self.gerados * 7) % 63,  # varia de forma previsível entre 18 e 80
        }


# ---------------------------- Uso ----------------------------

for usuario in UsuariosDeTeste(3):
    print(usuario)

# --------------------------- Testes --------------------------

# Conteúdo previsível: massa de teste reproduzível
assert list(UsuariosDeTeste(2)) == [
    {"login": "usuario_0001", "idade": 25},
    {"login": "usuario_0002", "idade": 32},
]

# [1] Nada é gerado antes de pedir
gerador = UsuariosDeTeste(1_000_000)
assert gerador.gerados == 0
next(gerador)
assert gerador.gerados == 1  # só 1 de 1 milhão foi criado

# [1] Toda idade fica entre os limites esperados
assert all(18 <= u["idade"] <= 80 for u in UsuariosDeTeste(500))

# [2] Memória: o objeto iterador tem tamanho fixo; a lista cresce com os itens
lista_pronta = list(UsuariosDeTeste(10_000))
tamanho_lista = sys.getsizeof(lista_pronta)  # só a lista, sem contar os dicionários
tamanho_iterador = sys.getsizeof(UsuariosDeTeste(10_000))
print(f"Lista com 10 mil usuários: {tamanho_lista:,} bytes (fora os dicionários)")
print(f"Iterador para 10 mil usuários: {tamanho_iterador} bytes")
assert tamanho_iterador < tamanho_lista

# [3] Iterador infinito: islice pega só os N primeiros
primeiros_5 = list(itertools.islice(UsuariosDeTeste(), 5))
assert [u["login"] for u in primeiros_5][-1] == "usuario_0005"

print("Todos os asserts passaram.")
