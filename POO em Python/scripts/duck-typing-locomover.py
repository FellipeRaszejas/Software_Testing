# Duck typing: polimorfismo SEM herança.
# "Se anda como pato e grasna como pato, é um pato."
# Python só verifica, na hora da chamada, se o objeto tem o método.


class Drone:  # não herda de Animal
    def locomover(self):
        return "Voando com hélices!"


class Gato:
    def locomover(self):
        return "Andando sobre 4 patas!"


class Pedra:
    pass  # não tem locomover()


def mover_todos(objetos):
    return [obj.locomover() for obj in objetos]


assert mover_todos([Drone(), Gato()]) == ["Voando com hélices!", "Andando sobre 4 patas!"]

try:
    mover_todos([Gato(), Pedra()])
except AttributeError as erro:
    print("Erro esperado:", erro)

print("Duck typing verificado.")
