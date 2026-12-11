# Classe e Objeto em Python

Este guia explica a diferença entre classe e objeto, como o Python cria cada objeto a partir do molde da classe, como isso se compara ao Java e como aplicar esse conceito em testes de software.

## Sumário

1. [Classe e objeto](#1-classe-e-objeto)
   - [Exemplo cotidiano](#11-exemplo-cotidiano)
2. [Como isso aparece no Python](#2-como-isso-aparece-no-python)
   - [Comparação com Java](#21-comparação-com-java)
3. [Aplicação em testes de software](#3-aplicação-em-testes-de-software)
4. [Código prático](#4-código-prático)
5. [Casos extras de verificação](#5-casos-extras-de-verificação)
   - [Classe, objeto e identidade](#51-classe-objeto-e-identidade)
   - [Type hints não são validados em tempo de execução](#52-type-hints-não-são-validados-em-tempo-de-execução)
6. [Resumo](#6-resumo)

## 1. Classe e objeto

A classe é o **molde** ou o projeto. Ela define a estrutura e os comportamentos esperados: quais atributos um objeto terá e o que ele sabe fazer.

O objeto, ou instância, é cada item concreto criado a partir desse molde. Objetos da mesma classe seguem a mesma estrutura, mas cada um tem seu próprio estado.

### 1.1 Exemplo cotidiano

Pense em uma forma de biscoito. Ela define o formato, mas cada biscoito pode ter um sabor ou uma cobertura diferente. Todos saem da mesma forma, e cada um é um objeto independente. O mesmo vale para uma planta de casa: ela é uma só, mas cada casa construída pode ter acabamentos diferentes.

## 2. Como isso aparece no Python

* Na definição da classe, `class NomeDaClasse:` descreve o molde. O método `__init__` inicializa os atributos de cada instância criada.
* Ao chamar `NomeDaClasse(...)`, o Python cria um objeto independente na memória, com seus próprios valores guardados em `self.<atributo>`.

### 2.1 Comparação com Java

Em Java, cada classe é declarada com modificadores e tipos explícitos, como `public class Conta`, e os campos e métodos também têm tipos declarados.

Em Python, a classe também define o molde e os métodos, mas com sintaxe mais enxuta. Os atributos são criados dinamicamente com `self`, e não há modificadores de acesso como `private` ou `public` na assinatura. Os type hints, como `codigo: str`, são apenas anotações.

## 3. Aplicação em testes de software

* **Modelos de dados reutilizáveis:** em vez de criar dicionários soltos para cada usuário, pedido ou resposta de serviço, uma classe padroniza os campos e as validações esperadas.
* **Massa de teste isolada:** cada instância, como `caso_1 = CasoDeTeste(...)` e `caso_2 = CasoDeTeste(...)`, guarda seu próprio estado sem vazar valores para outros cenários.
* **Comportamentos testáveis:** métodos dentro da classe encapsulam regras, como aplicar desconto, validar status ou simular uma ação, e facilitam asserções diretas.

## 4. Código prático

O código abaixo define a classe `CasoDeTeste` e cria dois objetos a partir dela. Ele pode ser executado no terminal ou no REPL.

```python
class CasoDeTeste:
    def __init__(self, codigo: str, modulo: str, status: str = "PENDENTE"):
        self.codigo = codigo
        self.modulo = modulo
        self.status = status

    def executar(self, passou: bool) -> str:
        self.status = "PASSOU" if passou else "FALHOU"
        return f"[{self.codigo}] ({self.modulo}) -> {self.status}"


# Cada instância é um objeto diferente criado a partir do mesmo molde
ct_login = CasoDeTeste("CT-01", "Autenticacao")
ct_pagamento = CasoDeTeste("CT-02", "Checkout", status="BLOQUEADO")

print(ct_login.executar(True))
print(ct_pagamento.executar(False))

assert ct_login.status == "PASSOU"
assert ct_pagamento.status == "FALHOU"
assert ct_login.codigo != ct_pagamento.codigo
```

Saída esperada:

```text
[CT-01] (Autenticacao) -> PASSOU
[CT-02] (Checkout) -> FALHOU
```

O objeto `ct_pagamento` começa com `status="BLOQUEADO"`, que foi informado na criação. O objeto `ct_login` usa o valor padrão, mas esse valor é trocado pelo método `executar()` depois que o teste roda.

## 5. Casos extras de verificação

### 5.1 Classe, objeto e identidade

```python
print(type(ct_login).__name__)         # CasoDeTeste
print(isinstance(ct_login, CasoDeTeste))  # True
print(ct_login is ct_pagamento)        # False: são objetos diferentes
print(ct_login.__dict__)               # os atributos do objeto
```

Resultado esperado:

```text
CasoDeTeste
True
False
{'codigo': 'CT-01', 'modulo': 'Autenticacao', 'status': 'PASSOU'}
```

O `__dict__` mostra os atributos da instância. Ele reflete o estado atual, por isso o `status` aparece como `PASSOU`, já que o método `executar()` foi chamado antes.

### 5.2 Type hints não são validados em tempo de execução

```python
c3 = CasoDeTeste("CT-03", 123)  # 123 é int, mas a anotação pede str
print(c3.modulo, type(c3.modulo).__name__)  # 123 int
```

O Python aceita o valor sem erro. As anotações de tipo servem para ferramentas de análise, como o `mypy`, e para a leitura do código. Se o tipo precisar ser garantido, é preciso validar dentro do próprio método, por exemplo com `isinstance()`.

## 6. Resumo

| Conceito | O que é | Exemplo |
|---|---|---|
| Classe | Molde que define atributos e comportamentos | `class CasoDeTeste:` |
| Objeto (instância) | Item concreto criado a partir da classe | `ct_login = CasoDeTeste("CT-01", "Login")` |
| `__init__` | Inicializa os atributos de cada instância | `self.status = status` |
| `self` | Referência ao próprio objeto | `self.codigo` |
| Estado próprio | Cada objeto guarda seus valores | `ct_login.status` é diferente de `ct_pagamento.status` |
| Valor padrão | Usado quando o argumento não é informado | `status: str = "PENDENTE"` |
| Type hint | Anotação, não validação em tempo de execução | `codigo: str` |