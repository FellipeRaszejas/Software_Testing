# Versão testável do exemplo dos animais.
# Mudanças em relação à ilustração:
#   1. locomover() RETORNA a string em vez de imprimir -> dá para verificar com assert.
#   2. Animal vira classe abstrata (ABC): esquecer de implementar locomover() vira erro
#      na criação do objeto, em vez de um "pass" que falha em silêncio.
from abc import ABC, abstractmethod


class Animal(ABC):
    def __init__(self, nome, especie):
        self.nome = nome
        self.especie = especie

    @abstractmethod
    def locomover(self) -> str:
        """Contrato: toda subclasse deve dizer como se locomove."""

    def ir_de_a_para_b(self) -> str:
        # Método da classe pai que usa o método polimórfico.
        return f"{self.nome} vai do Ponto A ao Ponto B: {self.locomover()}"


class Passaro(Animal):
    def locomover(self) -> str:
        return "Voando batendo asas!"


class Gato(Animal):
    def locomover(self) -> str:
        return "Andando sobre 4 patas!"


class Peixe(Animal):
    def locomover(self) -> str:
        return "Nadando mexendo nadadeiras!"


class Cobra(Animal):
    pass  # esqueceu de implementar locomover()


# ---------- Verificações (rode: python polimorfismo-animais-testavel.py) ----------

animais = [Passaro("Piu", "canário"), Gato("Mingau", "gato"), Peixe("Nemo", "palhaço")]

# 1. Mesmo comando, resultados diferentes
resultados = [a.locomover() for a in animais]
assert resultados == [
    "Voando batendo asas!",
    "Andando sobre 4 patas!",
    "Nadando mexendo nadadeiras!",
]

# 2. Todos são Animal (herança) -> podem ir na mesma lista
assert all(isinstance(a, Animal) for a in animais)

# 3. Método da classe pai chama a versão do filho
assert animais[1].ir_de_a_para_b() == "Mingau vai do Ponto A ao Ponto B: Andando sobre 4 patas!"

# 4. Classe abstrata não pode ser instanciada
try:
    Animal("Genérico", "?")
    raise AssertionError("deveria ter lançado TypeError")
except TypeError as erro:
    print("Animal:", erro)

# 5. Subclasse que não cumpre o contrato também não
try:
    Cobra("Kaa", "píton")
    raise AssertionError("deveria ter lançado TypeError")
except TypeError as erro:
    print("Cobra:", erro)

for a in animais:
    print(a.ir_de_a_para_b())

print("Todos os asserts passaram.")
