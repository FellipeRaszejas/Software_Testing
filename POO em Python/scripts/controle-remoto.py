# Classe abstrata com o módulo abc: exemplo do controle remoto (base: DIO).
# Marcadores de tema nos comentários:
#   [1] classe abstrata e contrato (ABC, @abstractmethod)
#   [2] propriedade abstrata (@property + @abstractmethod)
#   [3] método concreto na classe abstrata (reaproveitado pelas filhas)
#   [4] classes concretas que cumprem o contrato
# Rode: python controle-remoto.py
from abc import ABC, abstractmethod


# [1] Herdar de ABC transforma ControleRemoto em classe abstrata: não pode ser instanciada
class ControleRemoto(ABC):
    # [1] Método abstrato: só a assinatura; toda subclasse concreta DEVE implementar
    @abstractmethod
    def ligar(self) -> str:
        """Liga o aparelho e retorna a mensagem de status."""

    @abstractmethod
    def desligar(self) -> str:
        """Desliga o aparelho e retorna a mensagem de status."""

    # [2] Propriedade abstrata: @property por FORA, @abstractmethod por DENTRO.
    #     Substitui o @abstractproperty, obsoleto desde o Python 3.3.
    @property
    @abstractmethod
    def marca(self) -> str:
        """Marca do aparelho controlado."""

    # [3] Método concreto: já vem pronto e usa os métodos abstratos.
    #     Cada filha herda este método sem reescrever nada.
    def testar_ciclo(self) -> list[str]:
        return [self.ligar(), self.desligar(), f"Marca: {self.marca}"]


# [4] Classe concreta: implementa TODOS os itens abstratos
class ControleTV(ControleRemoto):
    def ligar(self):
        return "TV ligada!"

    def desligar(self):
        return "TV desligada!"

    @property
    def marca(self):  # [2] implementação da propriedade abstrata
        return "Philco"


class ControleArCondicionado(ControleRemoto):
    def ligar(self):
        return "Ar-condicionado ligado!"

    def desligar(self):
        return "Ar-condicionado desligado!"

    @property
    def marca(self):
        return "LG"


# [1] Subclasse incompleta: esqueceu desligar() e marca -> continua abstrata
class ControleSom(ControleRemoto):
    def ligar(self):
        return "Som ligado!"


# ---------------------------- Uso ----------------------------

# Polimorfismo: o mesmo laço funciona para qualquer controle que cumpra o contrato
for controle in [ControleTV(), ControleArCondicionado()]:
    for linha in controle.testar_ciclo():
        print(linha)

# --------------------------- Testes --------------------------

tv = ControleTV()
ar = ControleArCondicionado()

# [4] Cada classe concreta retorna o próprio comportamento
assert tv.ligar() == "TV ligada!"
assert ar.desligar() == "Ar-condicionado desligado!"

# [2] marca é propriedade: acessada sem parênteses
assert tv.marca == "Philco"
assert ar.marca == "LG"

# [3] Método concreto herdado usa a implementação de cada filha
assert tv.testar_ciclo() == ["TV ligada!", "TV desligada!", "Marca: Philco"]

# [1] Herança: todo controle concreto também é um ControleRemoto
assert isinstance(tv, ControleRemoto) and isinstance(ar, ControleRemoto)

# [1] A classe abstrata guarda a lista do que é obrigatório
assert ControleRemoto.__abstractmethods__ == frozenset({"ligar", "desligar", "marca"})

# [1] Classe abstrata não pode ser instanciada
try:
    ControleRemoto()
    raise AssertionError("deveria ter lançado TypeError")
except TypeError:
    pass

# [1] Subclasse incompleta também não, e o Python diz o que falta
assert ControleSom.__abstractmethods__ == frozenset({"desligar", "marca"})
try:
    ControleSom()
    raise AssertionError("deveria ter lançado TypeError")
except TypeError as erro:
    print("ControleSom:", erro)

# [2] Propriedade só de leitura: não tem setter
try:
    tv.marca = "Samsung"
    raise AssertionError("deveria ter lançado AttributeError")
except AttributeError:
    pass

print("Todos os asserts passaram.")
