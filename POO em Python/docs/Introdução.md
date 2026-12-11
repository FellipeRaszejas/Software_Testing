# Paradigmas de Programação e POO em Python

Este guia explica o que é um paradigma de programação, o que é a Programação Orientada a Objetos (POO) e seus quatro pilares, com um exemplo de conta bancária que mostra como as regras de saque podem ser testadas.

## Sumário

1. [O que é um paradigma](#1-o-que-é-um-paradigma)
2. [O que é a POO](#2-o-que-é-a-poo)
   - [Exemplo cotidiano](#21-exemplo-cotidiano)
3. [Pilares da POO](#3-pilares-da-poo)
   - [Abstração](#31-abstração)
   - [Encapsulamento](#32-encapsulamento)
   - [Herança](#33-herança)
   - [Polimorfismo](#34-polimorfismo)
4. [Como a POO ajuda em teste de software](#4-como-a-poo-ajuda-em-teste-de-software)
5. [Código prático](#5-código-prático)
6. [Cenários extras de teste](#6-cenários-extras-de-teste)
   - [Encapsulamento não é garantido pelo Python](#61-encapsulamento-não-é-garantido-pelo-python)
7. [Resumo](#7-resumo)

## 1. O que é um paradigma

Um paradigma de programação é um estilo ou uma abordagem para resolver problemas no código. Um mesmo objetivo pode ser alcançado por caminhos diferentes, cada um com suas premissas e consequências.

Um exemplo clássico é a decisão sobre café: não beber café é uma escolha, e beber café no copo é outra. Cada uma tem efeitos diferentes. Da mesma forma, cada paradigma organiza o código de um jeito, com vantagens e limites próprios.

## 2. O que é a POO

A Programação Orientada a Objetos (POO) modela coisas do mundo real, como uma `ContaBancaria`, um `Cliente` ou um `Saque`, como **objetos**. Cada objeto junta:

* **dados**, como `saldo` e `limite`;
* **comportamentos**, como `sacar()` e `depositar()`.

Em vez de espalhar variáveis e funções soltas pelo programa, a regra de negócio, como sacar dinheiro respeitando saldo e limite, fica dentro de um objeto com responsabilidades definidas.

### 2.1 Exemplo cotidiano

Pense em um caixa de banco. Você não mexe diretamente nos registros do sistema para retirar dinheiro. Você pede o saque ao caixa, que verifica o saldo e o limite e só então libera o valor. Na POO, o objeto `ContaBancaria` cumpre esse papel: quem usa a conta pede o saque, e a conta decide se ele é permitido.

## 3. Pilares da POO

### 3.1 Abstração

A abstração esconde os detalhes internos e expõe só o que importa para quem usa o objeto. Por exemplo, é possível chamar `conta.sacar(100)` sem precisar saber como o saldo é atualizado por dentro.

### 3.2 Encapsulamento

O encapsulamento protege o estado interno do objeto e controla como ele é alterado. A ideia é impedir mudanças diretas inválidas, como `conta.saldo = -9999` fora das regras de saque.

Em Python, esse controle depende de convenções e de recursos específicos, e não é imposto pela linguagem. A seção 6.1 mostra essa diferença na prática.

### 3.3 Herança

A herança cria classes especializadas a partir de uma classe mais geral, reaproveitando atributos e comportamentos comuns. Por exemplo, `ContaCorrente` e `ContaPoupanca` podem herdar de `ContaBancaria`, e cada uma acrescenta suas próprias regras.

### 3.4 Polimorfismo

O polimorfismo permite que objetos de tipos diferentes respondam à mesma mensagem, cada um do seu jeito. Por exemplo, `conta.sacar(100)` pode aplicar uma taxa na conta corrente e uma regra própria na poupança, sem que o código que chama o método precise saber qual tipo de conta está recebendo a mensagem.

## 4. Como a POO ajuda em teste de software

* **Regras de negócio centralizadas:** validar saldo, limite ou status dentro do próprio método facilita escrever testes unitários focados em cada regra, como saldo suficiente, saldo insuficiente, valor negativo e limite estourado.
* **Mocks, stubs e fixtures:** representar entidades do domínio e respostas de sistemas como objetos deixa os cenários de teste mais claros, reutilizáveis e fáceis de manter.
* **Isolamento de estado:** quando cada teste cria um novo objeto, em vez de mexer em variáveis globais, um caso de teste não contamina o próximo.

## 5. Código prático

O código abaixo define a classe `ContaBancaria`, com o método `sacar()`, e alguns testes de saque. Ele pode ser executado no terminal ou no REPL.

```python
class ContaBancaria:
    def __init__(self, titular: str, saldo: float = 0.0, limite_saque: float = 500.0):
        self.titular = titular
        self.saldo = saldo
        self.limite_saque = limite_saque

    def sacar(self, valor: float) -> tuple[bool, str]:
        if valor <= 0:
            return False, "Valor de saque deve ser maior que zero."
        if valor > self.limite_saque:
            return False, "Valor excede o limite por saque."
        if valor > self.saldo:
            return False, "Saldo insuficiente."

        self.saldo -= valor
        return True, f"Saque de R$ {valor:.2f} realizado."


# Cenários simples de teste na lógica do saque
conta = ContaBancaria("Fellipe", saldo=1000.0, limite_saque=500.0)

ok, msg = conta.sacar(200.0)
assert ok is True and conta.saldo == 800.0, msg

ok_invalido, msg_invalido = conta.sacar(900.0)
assert ok_invalido is False and conta.saldo == 800.0, msg_invalido

print("Testes de saque passaram! Saldo final:", conta.saldo)
```

Saída esperada:

```text
Testes de saque passaram! Saldo final: 800.0
```

Esse teste verifica dois casos: um saque válido, que reduz o saldo para `800.0`, e um saque acima do limite, que é recusado e não altera o saldo.

## 6. Cenários extras de teste

O segundo caso do código acima, `sacar(900.0)`, é recusado pelo limite de `500.0`, e não por falta de saldo. Por isso, ele não testa a regra de saldo insuficiente. Os casos abaixo cobrem as regras que faltaram:

```python
# Saldo insuficiente: o valor é válido, mas maior que o saldo
c2 = ContaBancaria("Ana", saldo=100.0)
ok, msg = c2.sacar(200.0)
assert ok is False and msg == "Saldo insuficiente.", msg

# Valor zero e negativo: recusados pela regra de valor positivo
ok, msg = c2.sacar(0)
assert ok is False and msg == "Valor de saque deve ser maior que zero.", msg
ok, msg = c2.sacar(-50)
assert ok is False and msg == "Valor de saque deve ser maior que zero.", msg

# Isolamento: cada teste cria a sua própria conta
c3 = ContaBancaria("Bruno", saldo=300.0)
assert c3.sacar(300.0)[0] is True and c3.saldo == 0.0

print("Cenários extras passaram!")
```

Saída esperada:

```text
Cenários extras passaram!
```

Esses casos cobrem as três regras que o código original não testa diretamente: saldo insuficiente, valor não positivo e o caso de saque igual ao saldo, que deve ser aceito.

### 6.1 Encapsulamento não é garantido pelo Python

No código original, o atributo `saldo` pode ser alterado diretamente, sem passar pelo método `sacar()`:

```python
c2 = ContaBancaria("Ana", saldo=100.0)
c2.saldo = -9999  # o Python aceita essa atribuição
```

Em Python, os atributos são públicos por padrão. O encapsulamento depende de convenções, como nomear o atributo com um underscore (`_saldo`), que indica uso interno. Para impedir alterações inválidas de fato, é preciso usar recursos como propriedades (`@property`), que validam o valor antes de aceitá-lo. Esse tema é mais avançado e pode ser estudado em uma próxima etapa.

## 7. Resumo

| Conceito | O que é | Exemplo |
|---|---|---|
| Paradigma | Estilo ou abordagem para resolver problemas | POO, funcional, procedural |
| Objeto | Junta dados e comportamentos | `ContaBancaria` |
| Abstração | Esconde detalhes e expõe o essencial | `conta.sacar(100)` |
| Encapsulamento | Controla como o estado é alterado | Validar o saque no próprio método |
| Herança | Classe especializada a partir de outra | `ContaCorrente(ContaBancaria)` |
| Polimorfismo | Tipos diferentes respondem à mesma mensagem | `sacar()` com regras diferentes por tipo |
| Isolamento em teste | Cada teste cria um objeto novo | `ContaBancaria("Ana", saldo=100.0)` |