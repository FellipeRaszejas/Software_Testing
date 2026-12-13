# Encapsulamento em Python versus Java

Este guia reúne os conceitos de encapsulamento: como proteger os dados internos de um objeto, como o Python usa convenções em vez de modificadores rígidos, como `@property` cria um intermediário entre o atributo e quem o usa, e por que isso importa em teste de software.

## Sumário

1. [O que é encapsulamento](#1-o-que-é-encapsulamento)
2. [Java versus Python](#2-java-versus-python)
3. [Convenções de acesso em Python](#3-convenções-de-acesso-em-python)
   - [Público: `saldo`](#31-público-saldo)
   - [Interno: `_saldo`](#32-interno-_saldo)
   - [Name mangling: `__saldo`](#33-name-mangling-__saldo)
4. [`@property`](#4-property)
   - [Somente leitura: atributo calculado](#41-somente-leitura-atributo-calculado)
   - [Leitura e escrita com validação](#42-leitura-e-escrita-com-validação)
   - [Exemplo cotidiano](#43-exemplo-cotidiano)
5. [Por que isso importa em teste de software](#5-por-que-isso-importa-em-teste-de-software)
6. [Retorno com `bool` ou com exceção](#6-retorno-com-bool-ou-com-exceção)
7. [Código de exemplo](#7-código-de-exemplo)
8. [Resumo](#8-resumo)

## 1. O que é encapsulamento

O encapsulamento protege os dados internos de um objeto e controla como eles são lidos ou alterados. Não faz sentido permitir que qualquer parte do código faça `conta.saldo = 1_000_000` ou altere regras sem passar por validações. Em vez disso, a classe oferece um intermediário claro, com métodos ou propriedades, que define o caminho permitido para ler e modificar o estado.

## 2. Java versus Python

| Aspecto | Java | Python |
|---|---|---|
| Controle de acesso | Palavras-chave rígidas em tempo de compilação: `private`, `protected`, `public` | Convenções de nome e `@property`, sem bloqueio rígido |
| Leitura e escrita | Métodos como `getSaldo()` e `setSaldo()` | Propriedades com `@property` e `@<nome>.setter`, lidas como atributo |
| Acesso de fora da classe | Bloqueado pelo compilador, quando o campo é `private` | Possível, mas indicado como uso interno pela convenção |

## 3. Convenções de acesso em Python

### 3.1 Público: `saldo`

Um atributo sem underline é acessível diretamente de fora da classe. Ele não tem proteção nenhuma, por isso é o caso mais exposto.

### 3.2 Interno: `_saldo`

Um underline simples no início indica que o atributo é de uso interno da classe. É uma convenção, e não uma proibição: o Python não impede o acesso. A mensagem é "evite mexer direto fora daqui".

### 3.3 Name mangling: `__saldo`

Dois underlines no início fazem o Python renomear o atributo internamente para `_NomeDaClasse__saldo`. Por exemplo, `__codigo_seguranca` dentro de `CofreDigital` vira `_CofreDigital__codigo_seguranca`. Isso dificulta alterações acidentais de fora e evita colisão de nomes em subclasses.

O name mangling não é uma proteção de segurança: o nome transformado continua acessível para quem souber a regra.

## 4. `@property`

O decorador `@property` permite ler um valor com sintaxe de atributo (`conta.saldo`), enquanto o código executa lógica de controle por trás. Ele tem duas partes:

* `@property` cria o **getter**: a leitura, sem parênteses.
* `@<nome>.setter` cria o **setter**: a atribuição controlada.

O padrão é:

```python
@property
def saldo(self):
    return self._saldo

@saldo.setter
def saldo(self, valor):
    ...
```

Um erro comum é colocar o valor como parâmetro do próprio `@property`, como em `@property def x(self, value):`. O getter recebe só `self`. O valor que chega na atribuição é tratado pelo setter.

### 4.1 Somente leitura: atributo calculado

Quando o valor é montado a partir de outros atributos e não deve ser alterado de fora, basta o `@property`, sem setter:

```python
class Pessoa:
    def __init__(self, nome: str, sobrenome: str):
        self.nome = nome
        self.sobrenome = sobrenome

    @property
    def nome_completo(self) -> str:
        return f"{self.nome.strip()} {self.sobrenome.strip()}"


p = Pessoa("Fellipe", "Silva")
p.nome_completo  # "Fellipe Silva"
p.nome_completo = "x"  # AttributeError: property 'nome_completo' ... has no setter
```

### 4.2 Leitura e escrita com validação

Quando a alteração precisa de regras, o setter faz a validação antes de guardar o valor:

```python
class Conta:
    def __init__(self, saldo: float = 0):
        self._saldo = 0.0
        self.saldo = saldo  # dispara o setter na criação

    @property
    def saldo(self) -> float:
        return self._saldo

    @saldo.setter
    def saldo(self, valor: float):
        if valor is None or valor < 0:
            raise ValueError("Saldo não pode ser negativo.")
        self._saldo = float(valor)
```

A verificação `valor is None` vem antes de `valor < 0`. Como o operador `or` para no primeiro teste verdadeiro, a comparação com `None` nunca acontece quando o valor é `None`.

Para valores padrão, uma forma comum é `self._x or 0`. Ela trata `None` como `0`, mas também trata qualquer valor falso, como `0.0` e `""`, da mesma forma. Quando só `None` deve ser tratado, teste explicitamente com `if value is None:`.

### 4.3 Exemplo cotidiano

Pense em um caixa eletrônico. Ninguém mexe no cofre diretamente: o cliente pede um saque, e o caixa verifica o saldo antes de liberar o valor. O `@property` com setter funciona assim: quem usa o objeto lê e altera o saldo pelo caminho permitido, e a validação acontece no meio do caminho.

## 5. Por que isso importa em teste de software

* **Garantia de invariantes:** se o saldo só muda por métodos ou setters que validam as regras, dá para testar com `assert` que tentativas inválidas são bloqueadas ou rejeitadas.
* **Desacoplamento:** os testes usam a interface pública (métodos de ação e `@property`), sem depender de detalhes internos que podem mudar de nome.
* **Detecção de vazamento de estado:** verificar o estado antes e depois de uma operação revela bugs silenciosos, como um saque que falha mas ainda desconta algum valor.

## 6. Retorno com `bool` ou com exceção

Os exemplos deste guia usam duas formas de sinalizar um problema:

* **`bool`:** o método devolve `True` ou `False` e o chamador decide o que fazer. Serve para resultados esperados, como um saque recusado por saldo insuficiente.
* **Exceção (`ValueError`):** o método interrompe a operação e obriga a tratar o erro. Serve para erros de uso, como tentar atribuir um saldo negativo.

Escolha uma forma por classe e mantenha a mesma em todos os métodos. Misturar as duas dificulta a leitura e os testes.

## 7. Código de exemplo

Os quatro blocos abaixo mostram os conceitos das seções anteriores. Podem ser executados no terminal ou no REPL, em sequência.

### 7.1 Leitura controlada e saque com validação

```python
class ContaBancaria:
    def __init__(self, titular: str, saldo_inicial: float = 0.0, limite_saque: float = 500.0):
        self.titular = titular
        self._saldo = 0.0
        self._limite_saque = limite_saque
        self.saldo = saldo_inicial  # passa pela validação do setter

    @property
    def saldo(self) -> float:
        # Intermediário de leitura: expõe o saldo sem permitir edição livre
        return self._saldo

    @saldo.setter
    def saldo(self, valor: float):
        if valor < 0:
            raise ValueError("Saldo inicial não pode ser negativo.")
        self._saldo = float(valor)

    def sacar(self, valor: float) -> bool:
        # Regra controlada: impede saque inválido e protege o estado interno
        if valor <= 0 or valor > self._limite_saque or valor > self._saldo:
            return False
        self._saldo -= valor
        return True

    def depositar(self, valor: float) -> bool:
        if valor <= 0:
            return False
        self._saldo += valor
        return True


conta = ContaBancaria("Fellipe", saldo_inicial=1000.0, limite_saque=500.0)

# Leitura controlada via @property
assert conta.saldo == 1000.0

# Tentativa de injetar saldo negativo é bloqueada
try:
    conta.saldo = -200.0
    assert False, "Deveria ter bloqueado saldo negativo"
except ValueError:
    assert conta.saldo == 1000.0

# Saque válido reduz o saldo; saque acima do limite não altera o saldo
assert conta.sacar(300.0) is True
assert conta.saldo == 700.0

assert conta.sacar(600.0) is False
assert conta.saldo == 700.0
```

### 7.2 Name mangling

```python
class CofreDigital:
    def __init__(self, codigo: str):
        self.__codigo_seguranca = codigo

    def conferir_codigo(self, tentativa: str) -> bool:
        return self.__codigo_seguranca == tentativa


cofre = CofreDigital("9988")
assert cofre.conferir_codigo("9988") is True
assert not hasattr(cofre, "__codigo_seguranca")
assert hasattr(cofre, "_CofreDigital__codigo_seguranca")
```

### 7.3 Atributo calculado somente leitura

```python
class Pessoa:
    def __init__(self, nome: str, sobrenome: str):
        self.nome = nome
        self.sobrenome = sobrenome

    @property
    def nome_completo(self) -> str:
        return f"{self.nome.strip()} {self.sobrenome.strip()}"


p = Pessoa("Fellipe", "Silva")
assert p.nome_completo == "Fellipe Silva"
```

### 7.4 Setter com validação em duas classes

```python
class Conta:
    def __init__(self, saldo: float = 0):
        self._saldo = 0.0
        self.saldo = saldo  # dispara o setter na criação

    @property
    def saldo(self) -> float:
        return self._saldo

    @saldo.setter
    def saldo(self, valor: float):
        if valor is None or valor < 0:
            raise ValueError("Saldo não pode ser negativo.")
        self._saldo = float(valor)

    def depositar(self, valor: float):
        if valor <= 0:
            raise ValueError("Depósito deve ser maior que zero.")
        self.saldo = self.saldo + valor

    def sacar(self, valor: float):
        if valor <= 0 or valor > self.saldo:
            raise ValueError("Saque inválido ou saldo insuficiente.")
        self.saldo = self.saldo - valor


class Computador:
    def __init__(self, modelo: str, volume: int = 50):
        self.modelo = modelo
        self._volume = 50
        self.volume = volume  # dispara o setter na criação

    @property
    def volume(self) -> int:
        return self._volume

    @volume.setter
    def volume(self, value: int):
        if value is None:
            value = 0
        if not (0 <= value <= 100):
            raise ValueError("Volume deve estar entre 0 e 100.")
        self._volume = value


conta = Conta(100)
conta.depositar(50)
assert conta.saldo == 150.0

conta.sacar(40)
assert conta.saldo == 110.0

try:
    conta.saldo = -10
    assert False
except ValueError:
    assert conta.saldo == 110.0

pc = Computador("Acer", volume=70)
assert pc.volume == 70
pc.volume = None  # tratado como 0 no setter
assert pc.volume == 0
```

## 8. Resumo

| Conceito | Como funciona | Exemplo |
|---|---|---|
| Público | Acesso direto | `conta.saldo` (sem proteção) |
| Interno | Underline simples, por convenção | `self._saldo` |
| Name mangling | Renomeado para `_Classe__atributo` | `self.__codigo` |
| Getter | `@property`, lido como atributo | `conta.saldo` |
| Setter | `@<nome>.setter`, com validação | `conta.saldo = 100` |
| Somente leitura | `@property` sem setter | `pessoa.nome_completo` |
| Validação de `None` | `if valor is None:` | Trata só `None` |
| Erro de uso | Exceção (`ValueError`) | Saldo negativo |
| Resultado esperado | `bool` | Saque recusado |