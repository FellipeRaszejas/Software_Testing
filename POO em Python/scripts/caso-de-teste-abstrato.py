# Classe abstrata aplicada a testes de software: um "executor" de casos de teste.
# Marcadores de tema nos comentários:
#   [1] contrato: o que todo caso de teste precisa ter
#   [2] fluxo fixo na classe abstrata (preparar -> executar -> verificar)
#   [3] casos de teste concretos
# Rode: python caso-de-teste-abstrato.py
from abc import ABC, abstractmethod


class CasoDeTeste(ABC):
    # [1] Propriedade abstrata: todo caso precisa de um identificador
    @property
    @abstractmethod
    def id(self) -> str: ...

    # [1] Métodos abstratos: cada caso define sua ação e sua verificação
    @abstractmethod
    def executar(self): ...

    @abstractmethod
    def verificar(self, resultado) -> bool: ...

    # [2] Método concreto opcional: filhas PODEM sobrescrever, mas não são obrigadas
    def preparar(self):
        pass

    # [2] Fluxo fixo, igual para todos os casos (padrão Template Method)
    def rodar(self) -> str:
        self.preparar()
        try:
            resultado = self.executar()
        except Exception as erro:  # erro inesperado na execução
            return f"{self.id}: ERRO ({type(erro).__name__})"
        status = "PASSOU" if self.verificar(resultado) else "FALHOU"
        return f"{self.id}: {status}"


# [3] Função sob teste (System Under Test)
def e_maior_idade(idade):
    return idade >= 18


class CT01MaiorIdadeLimite(CasoDeTeste):
    id = "CT01"  # atributo de classe também satisfaz a propriedade abstrata

    def executar(self):
        return e_maior_idade(18)

    def verificar(self, resultado):
        return resultado is True


class CT02MenorIdadeLimite(CasoDeTeste):
    id = "CT02"

    def executar(self):
        return e_maior_idade(17)

    def verificar(self, resultado):
        return resultado is False


class CT03ListaVazia(CasoDeTeste):
    id = "CT03"

    def preparar(self):  # [2] sobrescreve o método opcional
        self.dados = []

    def executar(self):
        return self.dados[0]  # IndexError de propósito

    def verificar(self, resultado):
        return resultado is not None


class CT04ExpectativaErrada(CasoDeTeste):
    id = "CT04"

    def executar(self):
        return e_maior_idade(20)

    def verificar(self, resultado):
        return resultado is False  # expectativa incorreta de propósito


# ---------------------------- Uso ----------------------------

suite = [CT01MaiorIdadeLimite(), CT02MenorIdadeLimite(), CT03ListaVazia(), CT04ExpectativaErrada()]
relatorio = [caso.rodar() for caso in suite]
for linha in relatorio:
    print(linha)

# --------------------------- Testes --------------------------

assert relatorio == ["CT01: PASSOU", "CT02: PASSOU", "CT03: ERRO (IndexError)", "CT04: FALHOU"]

# [1] Caso sem verificar() não pode ser criado: o erro aparece antes de rodar a suíte
class CT05Incompleto(CasoDeTeste):
    id = "CT05"

    def executar(self):
        return True


try:
    CT05Incompleto()
    raise AssertionError("deveria ter lançado TypeError")
except TypeError:
    pass

print("Todos os asserts passaram.")
