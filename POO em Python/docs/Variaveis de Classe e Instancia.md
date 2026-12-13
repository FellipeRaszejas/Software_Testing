# Atributos de Classe e Atributos de Instância em Python

Este guia explica a diferença entre atributos de classe e de instância e mostra onde cada um fica guardado na memória. Também cobre o que acontece ao alterar cada tipo e como verificar esse comportamento com `assert`, com paralelos com Java.

## Sumário

1. [Definições](#1-definições)
2. [Exemplo: classe Estudante](#2-exemplo-classe-estudante)
3. [Correção da anotação da aula](#3-correção-da-anotação-da-aula)
4. [Onde cada atributo mora: verificação com assert](#4-onde-cada-atributo-mora-verificação-com-assert)
5. [Armadilha: atributo de classe mutável](#5-armadilha-atributo-de-classe-mutável)
6. [Comparação com Java](#6-comparação-com-java)
7. [Uso em testes de software](#7-uso-em-testes-de-software)
8. [Tabela-resumo](#8-tabela-resumo)

---

## 1. Definições

**Atributo de instância:** valor que pertence a **um objeto específico**. É criado com `self.atributo = valor`, normalmente dentro do `__init__`, e cada objeto guarda o seu.

**Atributo de classe:** valor que pertence à **classe**. É declarado no corpo da classe, fora dos métodos, e existe uma única vez, compartilhado por todos os objetos.

**Exemplo cotidiano:** numa sala de aula, o nome da escola escrito na porta é um só para todos os alunos (atributo de classe). Já o nome e a matrícula de cada aluno, como no crachá, são individuais (atributos de instância). Se a escola trocar a placa da porta, todos passam a "ver" o nome novo. Se um aluno trocar o próprio crachá, isso não muda nada para os outros.

---

## 2. Exemplo: classe Estudante

Arquivo: [`estudante-atributos.py`](estudante-atributos.py)

```python
class Estudante:
    escola = "Senai"

    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula

    def __str__(self):
        return f" {self.nome} - {self.matricula} - {self.escola}"


def mostrar_valores(*objs):
    for obj in objs:
        print(obj)


aluno_01 = Estudante("Guilherme", 1)
aluno_02 = Estudante("Casio", 2)

aluno_01.matricula = 3
mostrar_valores(aluno_01, aluno_02)
```

### 2.1 Explicação

| Linha / trecho | O que faz |
|---|---|
| `escola = "Senai"` | Atributo de **classe**, guardado uma vez em `Estudante` |
| `self.nome`, `self.matricula` | Atributos de **instância**, criados em cada objeto pelo `__init__` |
| `__str__` | Define o texto que `print(obj)` e `str(obj)` exibem |
| `self.escola` dentro de `__str__` | O objeto não tem `escola`, então o Python **busca na classe** |
| `*objs` | Empacota todos os argumentos posicionais em uma **tupla**, o que permite passar 1, 2 ou N objetos |
| `aluno_01.matricula = 3` | Troca a matrícula **só** de `aluno_01` |

**Saída esperada:**

```text
 Guilherme - 3 - Senai
 Casio - 2 - Senai
```

> **Observação sobre o código original:** o f-string começa com um espaço (`f" {self.nome}..."`), e por isso cada linha da saída começa com espaço. Não é um erro de sintaxe, mas em testes isso quebra comparações exatas: `str(aluno_01) == "Guilherme - 3 - Senai"` daria `False`. Corrigido:

```python
def __str__(self):
    return f"{self.nome} - {self.matricula} - {self.escola}"
```

### 2.2 Ordem de busca de um atributo

Ao ler `obj.atributo`, o Python procura nesta ordem:

1. no próprio objeto (`obj.__dict__`);
2. na classe do objeto;
3. nas classes pai (herança, seguindo o MRO, *Method Resolution Order*);
4. se não achar em nenhum lugar, lança `AttributeError`.

Esse mesmo mecanismo faz o polimorfismo funcionar (ver o guia [Herança e Polimorfismo](../heranca-polimorfismo-python/heranca-polimorfismo.md)).

---

## 3. Correção da anotação da aula

Anotação original:

> "Todos os objetos nascem com o mesmo número de atributos de classe e de instância. Atributos de instância são diferentes para cada objeto (cada objeto tem uma cópia), já os atributos de classe são compartilhados entre os objetos."

| Trecho | Situação | Explicação |
|---|---|---|
| "Atributos de classe são compartilhados entre os objetos" | ✅ Correto | Existe uma única cópia, na classe |
| "Atributos de instância são diferentes para cada objeto" | ✅ Correto, com ajuste | Cada objeto tem **o seu próprio** atributo, e não "uma cópia" de algo da classe. Os valores **podem** ser iguais (dois alunos chamados "Ana"), mas são guardados separadamente |
| "nascem com o mesmo número de atributos de classe e de instância" | ⚠️ Impreciso | (a) Atributos de classe **não** são colocados dentro do objeto: o objeto só os encontra pela busca na classe. (b) Em Python, o "mesmo número" vale só no momento da criação, se todos passarem pelo mesmo `__init__`. Depois disso, um objeto pode ganhar atributos novos (`aluno_02.idade = 17`) sem afetar os outros |

Versão corrigida da anotação:

> Todo objeto criado pelo mesmo `__init__` começa com os mesmos atributos de instância, cada um com valor próprio e guardado no objeto. Atributos de classe ficam guardados na classe, uma única vez, e são compartilhados: o objeto os acessa por busca, sem cópia. Em Python, um objeto ainda pode ganhar atributos de instância depois de criado.

---

## 4. Onde cada atributo mora: verificação com assert

A função `vars(obj)` retorna o dicionário interno do objeto (`obj.__dict__`), ou seja, os atributos guardados **nele**.

Arquivo: [`estudante-atributos-testavel.py`](estudante-atributos-testavel.py)

```python
class Estudante:
    escola = "Senai"

    def __init__(self, nome, matricula):
        self.nome = nome
        self.matricula = matricula

    def __str__(self):
        return f"{self.nome} - {self.matricula} - {self.escola}"


aluno_01 = Estudante("Guilherme", 1)
aluno_02 = Estudante("Casio", 2)

# 1. O objeto guarda SÓ os atributos de instância
assert vars(aluno_01) == {"nome": "Guilherme", "matricula": 1}
assert "escola" not in vars(aluno_01)
assert Estudante.__dict__["escola"] == "Senai"

# 2. Alterar atributo de instância afeta só aquele objeto
aluno_01.matricula = 3
assert (aluno_01.matricula, aluno_02.matricula) == (3, 2)
assert str(aluno_01) == "Guilherme - 3 - Senai"

# 3. Alterar o atributo pela CLASSE afeta todos os objetos
Estudante.escola = "Senai SP"
assert aluno_01.escola == aluno_02.escola == "Senai SP"

# 4. Atribuir pelo OBJETO não altera a classe: cria atributo de instância (shadowing)
aluno_01.escola = "DIO"
assert vars(aluno_01)["escola"] == "DIO"
assert aluno_02.escola == "Senai SP"
assert Estudante.escola == "Senai SP"

# 5. Apagar o atributo de instância faz a busca voltar para a classe
del aluno_01.escola
assert aluno_01.escola == "Senai SP"

# 6. Objetos da mesma classe podem ter quantidades diferentes de atributos
aluno_02.idade = 17
assert len(vars(aluno_02)) == 3 and len(vars(aluno_01)) == 2

print(aluno_01)
print(aluno_02)
print("Todos os asserts passaram.")
```

**Saída esperada:**

```text
Guilherme - 3 - Senai SP
Casio - 2 - Senai SP
Todos os asserts passaram.
```

### 4.1 Ler × escrever pelo objeto

O ponto que mais gera erro é a **assimetria** entre ler e escrever:

| Operação | Pelo objeto (`aluno_01.escola`) | Pela classe (`Estudante.escola`) |
|---|---|---|
| **Ler** | Busca no objeto. Se não achar, busca na classe | Lê o valor da classe |
| **Escrever** (`=`) | Cria ou altera um atributo **no objeto**, e a classe não muda (*shadowing*) | Altera o valor para **todos** os objetos que não têm atributo próprio com esse nome |

*Shadowing* (sombreamento): um atributo de instância com o mesmo nome "esconde" o atributo de classe, mas só naquele objeto.

---

## 5. Armadilha: atributo de classe mutável

Se o atributo de classe for **mutável** (`list`, `dict`, `set`), métodos como `.append()` alteram o objeto compartilhado sem fazer atribuição. Nesse caso não há *shadowing*: todos os objetos são afetados.

Arquivo: [`atributo-classe-mutavel.py`](atributo-classe-mutavel.py)

```python
class TurmaErrada:
    alunos = []  # uma única lista, guardada na classe

    def adicionar(self, nome):
        self.alunos.append(nome)


turma_a = TurmaErrada()
turma_b = TurmaErrada()
turma_a.adicionar("Guilherme")

assert turma_b.alunos == ["Guilherme"]  # turma_b recebeu um aluno que não é dela
assert turma_a.alunos is turma_b.alunos  # é o MESMO objeto lista


class TurmaCorreta:
    def __init__(self):
        self.alunos = []  # uma lista nova para cada objeto

    def adicionar(self, nome):
        self.alunos.append(nome)


turma_a = TurmaCorreta()
turma_b = TurmaCorreta()
turma_a.adicionar("Guilherme")

assert turma_a.alunos == ["Guilherme"]
assert turma_b.alunos == []
assert turma_a.alunos is not turma_b.alunos

print("Armadilha do atributo de classe mutável verificada.")
```

**Saída esperada:**

```text
Armadilha do atributo de classe mutável verificada.
```

| Operação em atributo de classe | Exemplo | Efeito |
|---|---|---|
| Atribuição pelo objeto | `self.alunos = [...]` | Cria um atributo de instância, e a classe não muda |
| Mutação pelo objeto | `self.alunos.append(x)` | Altera a lista **compartilhada**, afetando todos |
| Regra prática | — | Valores mutáveis por objeto devem ser criados no `__init__` |

O operador `is` compara **identidade**, isto é, se as duas variáveis apontam para o mesmo objeto na memória. Já o `==` compara **valor**.

---

## 6. Comparação com Java

```java
class Estudante {
    static String escola = "Senai";   // atributo de classe
    String nome;                      // atributo de instância
    int matricula;

    Estudante(String nome, int matricula) {
        this.nome = nome;
        this.matricula = matricula;
    }

    @Override
    public String toString() {
        return nome + " - " + matricula + " - " + escola;
    }
}
```

| Tema | Python | Java |
|---|---|---|
| Atributo de classe | Declarado no corpo da classe: `escola = "Senai"` | `static String escola = "Senai";` |
| Atributo de instância | Criado em tempo de execução: `self.nome = nome` | Declarado como campo: `String nome;` |
| Texto do objeto | `__str__` | `toString()` |
| Atribuir atributo de classe pelo objeto | Cria atributo de instância (shadowing) | Altera o campo `static` (compartilhado), e o compilador apenas avisa |
| Criar atributo novo depois do objeto pronto | Permitido (`obj.idade = 17`) | Não compila: os campos são fixos na classe |
| Quantidade variável de argumentos | `*objs` (tupla) | `Object... objs` (varargs, um array) |

---

## 7. Uso em testes de software

| Situação | Tipo de atributo adequado |
|---|---|
| URL base do ambiente, timeout padrão, versão da API | De classe (configuração comum a todos os casos) |
| Dados de cada caso de teste (usuário, senha, resultado esperado) | De instância |
| Lista de resultados ou de erros coletados | De instância, criada no `__init__` (evita o vazamento entre testes da seção 5) |

**Risco real em testes:** um atributo de classe mutável faz um teste "vazar" dados para o seguinte. Assim, o teste B pode passar ou falhar conforme o teste A tenha rodado antes. Esse problema se chama **dependência de ordem**, e os testes que passam e falham sem mudança no código são chamados de *flaky tests*.

---

## 8. Tabela-resumo

| Característica | Atributo de classe | Atributo de instância |
|---|---|---|
| Onde é declarado | Corpo da classe, fora dos métodos | `self.x = ...`, normalmente no `__init__` |
| Onde fica guardado | `Classe.__dict__` (uma vez) | `obj.__dict__` (em cada objeto) |
| Compartilhado entre objetos | Sim | Não |
| Alterar para todos | `Classe.atributo = valor` | — |
| `obj.atributo = valor` | Cria atributo de instância (shadowing) | Altera só esse objeto |
| Cuidado principal | Valores mutáveis são compartilhados | — |
| Equivalente em Java | `static` | Campo comum |
| Verificar | `Classe.__dict__` | `vars(obj)` |