# Classes Abstratas em Python

Este guia explica o que é uma classe abstrata e como criá-la com o módulo `abc`, incluindo métodos e propriedades abstratas e métodos concretos dentro dela. Também mostra como testar o contrato que ela impõe. O exemplo principal segue o do curso de POO com Python da DIO (controle remoto), atualizado para a sintaxe atual. O exemplo final aplica o conceito a casos de teste.

## Sumário

1. [O que é uma classe abstrata](#1-o-que-é-uma-classe-abstrata)
2. [O módulo abc](#2-o-módulo-abc)
3. [Exemplo: controle remoto](#3-exemplo-controle-remoto)
4. [Atualização em relação ao material da DIO](#4-atualização-em-relação-ao-material-da-dio)
5. [Regras e erros comuns](#5-regras-e-erros-comuns)
6. [Aplicação em testes: casos de teste abstratos](#6-aplicação-em-testes-casos-de-teste-abstratos)
7. [Classe abstrata × interface](#7-classe-abstrata--interface)
8. [Comparação com Java](#8-comparação-com-java)
9. [Tabela-resumo](#9-tabela-resumo)

> **Convenção de comentários usada nos códigos:** os marcadores `[n]` ligam blocos do mesmo tema, mesmo que estejam distantes no arquivo. Cada arquivo lista o significado dos seus marcadores no cabeçalho.

---

## 1. O que é uma classe abstrata

**Classe abstrata** é uma classe que **não pode ser instanciada**. Ela existe para definir um **contrato**, isto é, o que toda subclasse deve ter, sem obrigatoriamente dizer como cada uma faz. As subclasses que implementam todo o contrato são chamadas de **classes concretas** e, essas sim, geram objetos.

**Exemplo cotidiano:** todo controle remoto precisa ter "ligar", "desligar" e uma marca. "Controle remoto" sozinho é uma ideia: não existe na loja um controle genérico que não controle nada. O que existe é o controle **da TV**, que liga a TV, e o controle **do ar-condicionado**, que liga o ar. A ideia geral é a classe abstrata, e cada controle real é uma classe concreta.

| Conceito | Significado |
|---|---|
| Contrato | Lista de métodos e propriedades que toda subclasse concreta deve implementar |
| Método abstrato | Método declarado (nome e parâmetros) e sem implementação útil, que a subclasse é obrigada a implementar |
| Método concreto | Método com implementação, que as subclasses herdam prontos |
| Classe concreta | Subclasse que implementou todos os itens abstratos e pode ser instanciada |
| Abstração (pilar da POO) | Expor só o essencial ("o controle liga") e esconder os detalhes ("como o sinal infravermelho é enviado") |

Relação com o guia anterior: na seção 4 do guia [Herança e Polimorfismo](../heranca-polimorfismo-python/heranca-polimorfismo.md), `Animal` já virava abstrata para impedir que uma subclasse esquecesse `locomover()`.

---

## 2. O módulo abc

O Python não tem uma palavra-chave como `abstract`. As classes abstratas vêm do módulo da biblioteca padrão `abc` (*Abstract Base Classes*).

| Recurso | Uso |
|---|---|
| `ABC` | Classe base: `class ControleRemoto(ABC):` torna a classe abstrata |
| `@abstractmethod` | Decorador que marca um método (ou propriedade) como obrigatório |
| `@property` + `@abstractmethod` | Propriedade abstrata, com `@property` **por fora** e `@abstractmethod` **por dentro** |
| `Classe.__abstractmethods__` | Conjunto (`frozenset`) com os nomes que ainda faltam implementar |
| `abstractproperty` | **Obsoleto** desde o Python 3.3. Ainda existe, mas não deve ser usado (ver seção 4) |

**Propriedade** (`@property`): método acessado como atributo, sem parênteses (`tv.marca`, e não `tv.marca()`). Sem um *setter*, fica só de leitura.

---

## 3. Exemplo: controle remoto

Arquivo: [`controle-remoto.py`](controle-remoto.py)

```python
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
```

**Saída esperada** (Python 3.13):

```text
TV ligada!
TV desligada!
Marca: Philco
Ar-condicionado ligado!
Ar-condicionado desligado!
Marca: LG
ControleSom: Can't instantiate abstract class ControleSom without an implementation for abstract methods 'desligar', 'marca'
Todos os asserts passaram.
```

> O texto da mensagem de `TypeError` muda entre versões do Python, mas o tipo da exceção não. Por isso os testes verificam o tipo, e não o texto.

### 3.1 Explicação

| Trecho | Marcador | O que faz |
|---|---|---|
| `class ControleRemoto(ABC)` | [1] | Torna a classe abstrata. `ControleRemoto()` lança `TypeError` |
| `@abstractmethod def ligar(self)` | [1] | Entra no contrato. O corpo é só a *docstring* (texto entre `"""`), que basta como corpo e já documenta o método |
| `@property` + `@abstractmethod` | [2] | `marca` entra no contrato como propriedade |
| `testar_ciclo()` | [3] | Método concreto na classe abstrata: as filhas herdam e ele chama a implementação de cada uma |
| `ControleSom` | [1] | Implementou só `ligar()`. Continua abstrata e não pode ser instanciada |
| `__abstractmethods__` | [1] | Permite **testar o próprio contrato**: confere exatamente o que é obrigatório |

**Quando o erro aparece:** na **criação** do objeto, e não na chamada do método. Isso é melhor do que o `pass` simples numa classe comum, que deixa o objeto ser criado e falha em silêncio depois. A comparação completa entre `pass`, `NotImplementedError` e `@abstractmethod` está no guia de herança.

---

## 4. Atualização em relação ao material da DIO

O código da aula (repositório `trilha-python-dio`, módulo 02, aula 09) usa esta forma para a propriedade abstrata:

```python
from abc import ABC, abstractmethod, abstractproperty

class ControleRemoto(ABC):
    @property
    @abstractproperty
    def marca(self):
        pass
```

| Ponto | Situação | Explicação |
|---|---|---|
| `abstractproperty` | ⚠️ Obsoleto (*deprecated*) desde o Python 3.3 | A documentação oficial do módulo `abc` indica usar `@property` com `@abstractmethod`. Ainda funciona, mas pode ser removido no futuro, e ferramentas como linters apontam o uso |
| `@property` sobre `@abstractproperty` | Redundante | `abstractproperty` já é uma propriedade, então a linha `@property` era desnecessária |
| Métodos com `print()` | Funciona, mas dificulta testes | Neste guia os métodos **retornam** a mensagem, o que permite verificar com `assert` |

Forma atual:

```python
@property
@abstractmethod
def marca(self) -> str: ...
```

**Ordem dos decoradores:** `@abstractmethod` deve ser o decorador **mais interno**, logo acima do `def`. Na ordem invertida, a própria definição da classe falha com `AttributeError: attribute '__isabstractmethod__' of 'property' objects is not writable` (testado no Python 3.13).

---

## 5. Regras e erros comuns

| Situação | Resultado | Por quê |
|---|---|---|
| `ControleRemoto()` | `TypeError` | Classe abstrata não pode ser instanciada |
| Subclasse sem todos os métodos abstratos | `TypeError` ao criar o objeto | A subclasse continua abstrata |
| `@abstractmethod` **sem** herdar de `ABC` | Nada é bloqueado, e o objeto é criado normalmente | Quem aplica a verificação é a metaclasse `ABCMeta`, que vem junto com `ABC` |
| Classe abstrata com `__init__` e atributos | Permitido | As filhas podem herdar o construtor e usar `super().__init__(...)` |
| Classe abstrata com métodos concretos | Permitido | Ex.: `testar_ciclo()` |
| Método abstrato **com** corpo | Permitido | A filha pode reaproveitar esse corpo com `super().metodo()`, mas continua obrigada a implementar |
| Implementar propriedade abstrata com atributo de classe (`id = "CT01"`) | Permitido | O nome passa a existir na subclasse, e isso basta (usado na seção 6) |

**Metaclasse:** a "classe de uma classe", que controla como as classes são criadas. `ABC` é um atalho para `metaclass=ABCMeta`. Basta saber que é ela que faz a verificação do contrato.

---

## 6. Aplicação em testes: casos de teste abstratos

Um uso natural em QA é um **executor de casos de teste**. A classe abstrata `CasoDeTeste` define o contrato (todo caso tem `id`, `executar()` e `verificar()`) e um fluxo fixo `rodar()`: preparar, executar e verificar. Cada caso concreto escreve só o que muda. O padrão de ter um método concreto que fixa a sequência e chama os abstratos se chama **Template Method**.

**Exemplo cotidiano:** num laboratório, todo exame segue o mesmo protocolo (identificar a amostra, executar o exame, comparar com a referência). O que muda de um exame para outro é só o procedimento e o valor de referência.

Arquivo: [`caso-de-teste-abstrato.py`](caso-de-teste-abstrato.py)

```python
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
```

**Saída esperada:**

```text
CT01: PASSOU
CT02: PASSOU
CT03: ERRO (IndexError)
CT04: FALHOU
Todos os asserts passaram.
```

### 6.1 Os três status do relatório

| Status | Significado | Exemplo |
|---|---|---|
| PASSOU | O resultado bateu com o esperado | CT01, CT02 |
| FALHOU | O código rodou, mas o resultado (ou a expectativa) não bate | CT04: a expectativa está errada de propósito |
| ERRO | Uma exceção inesperada interrompeu a execução | CT03: `IndexError` ao acessar lista vazia |

Essa separação entre **falha** (*failure*) e **erro** (*error*) é a mesma usada pelo `unittest` e pelo `pytest`. Uma falha costuma indicar um defeito no comportamento, ou um caso de teste mal escrito. Um erro indica que o teste nem conseguiu chegar à verificação.

> `unittest.TestCase`, da biblioteca padrão, segue a mesma ideia: `setUp()` corresponde a `preparar()`, e o executor do framework controla o fluxo. Este exemplo mostra o mecanismo por dentro. Em projeto real, use `pytest` ou `unittest`.

---

## 7. Classe abstrata × interface

O Python não tem a palavra-chave `interface`. Uma classe abstrata **só com métodos abstratos** (sem atributos nem métodos concretos) cumpre o papel de interface.

| | Classe abstrata | "Interface" (ABC só com abstratos) | `typing.Protocol` |
|---|---|---|---|
| Pode ter métodos concretos | Sim | Não, por convenção | Pode, mas o uso típico é só declarar |
| Pode ter `__init__` e atributos | Sim | Não, por convenção | Só anotações |
| A subclasse precisa herdar | Sim | Sim | **Não** (duck typing verificado por ferramentas) |
| Quando o contrato é verificado | Na criação do objeto | Na criação do objeto | Só por verificadores estáticos, como mypy e Pylance |
| Exemplo neste guia | `CasoDeTeste` (tem `rodar()`) | `ControleRemoto` sem `testar_ciclo()` | — |

---

## 8. Comparação com Java

```java
abstract class ControleRemoto {
    abstract String ligar();
    abstract String desligar();
    abstract String getMarca();          // Java não tem property: usa getter

    List<String> testarCiclo() {          // método concreto
        return List.of(ligar(), desligar(), "Marca: " + getMarca());
    }
}

class ControleTV extends ControleRemoto {
    @Override String ligar() { return "TV ligada!"; }
    @Override String desligar() { return "TV desligada!"; }
    @Override String getMarca() { return "Philco"; }
}
```

| Tema | Python | Java |
|---|---|---|
| Declarar classe abstrata | `class X(ABC):` | `abstract class X` |
| Método abstrato | `@abstractmethod` + `def`, com corpo `...` ou *docstring* | `abstract String ligar();` (sem corpo) |
| Propriedade abstrata | `@property` + `@abstractmethod` | Getter abstrato (`getMarca()`) |
| Interface | ABC só com abstratos, ou `Protocol` | `interface` (`implements`), com herança múltipla de interfaces |
| Herança múltipla de classes | Permitida | Não permitida (só de interfaces) |
| Esquecer de implementar | `TypeError` em **tempo de execução**, ao instanciar | Erro de **compilação** |
| Instanciar a abstrata | `TypeError` | Erro de compilação |

---

## 9. Tabela-resumo

| Conceito | Em Python | Ponto-chave |
|---|---|---|
| Classe abstrata | `class X(ABC):` | Define o contrato e não gera objetos |
| Método abstrato | `@abstractmethod` | Obrigatório nas subclasses concretas |
| Propriedade abstrata | `@property` por fora, `@abstractmethod` por dentro | `abstractproperty` está obsoleto |
| Método concreto na abstrata | `def` normal | Herdado pronto. Base do Template Method |
| Classe concreta | Subclasse que implementa tudo | É a única que pode ser instanciada |
| Erro de contrato | `TypeError` ao instanciar | Aparece cedo, antes de qualquer chamada |
| Testar o contrato | `Classe.__abstractmethods__` | Confere exatamente o que é obrigatório |
| Interface | ABC só com abstratos, ou `typing.Protocol` | Não existe a palavra-chave `interface` |

---

## Fontes

- Documentação oficial do módulo `abc` (português): <https://docs.python.org/pt-br/3/library/abc.html>
- Repositório de aulas da DIO, módulo de POO, aula 09 (classes abstratas): <https://github.com/digitalinnovationone/trilha-python-dio>