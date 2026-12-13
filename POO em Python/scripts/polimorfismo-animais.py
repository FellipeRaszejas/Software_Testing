# Polimorfismo com herança: o mesmo comando locomover(), comportamentos diferentes.
# Código da ilustração completado com o mínimo necessário para executar:
# a imagem mostra "classe" (pseudocódigo); em Python a palavra-chave é "class".


class Animal:
    """Classe pai (superclasse): guarda o que é comum a todos os animais."""

    def __init__(self, nome, especie):
        self.nome = nome
        self.especie = especie

    def locomover(self):
        pass  # Cada filho resolve o seu! (ver versão testável para uma opção melhor)


class Passaro(Animal):
    def locomover(self):  # sobrescreve (override) o método da classe pai
        print("Voando batendo asas!")


class Gato(Animal):
    def locomover(self):
        print("Andando sobre 4 patas!")


class Peixe(Animal):
    def locomover(self):
        print("Nadando mexendo nadadeiras!")


passaro = Passaro("Piu", "canário")
gato = Gato("Mingau", "gato doméstico")
peixe = Peixe("Nemo", "peixe-palhaço")

# Polimorfismo: o laço não sabe (nem precisa saber) o tipo concreto de cada objeto.
for animal in [passaro, gato, peixe]:
    animal.locomover()  # Voa, anda, nada!
