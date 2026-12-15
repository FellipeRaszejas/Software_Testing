# Indentação e Blocos em Python

Este guia explica como o Python delimita blocos de código usando dois-pontos e indentação, em vez das chaves `{}` de Java, PHP e JavaScript. Ele mostra:

- os erros de indentação e o que cada mensagem significa;
- como um recuo errado muda a lógica do programa sem gerar erro nenhum;
- como configurar o editor para evitar esses problemas.

## Sumário

1. [O que é um bloco](#1-o-que-é-um-bloco)
2. [Chaves × indentação](#2-chaves--indentação)
3. [Regras da indentação em Python](#3-regras-da-indentação-em-python)
4. [Exemplo da aula: sacar](#4-exemplo-da-aula-sacar)
5. [Erros de indentação](#5-erros-de-indentação)
6. [Indentação errada que não gera erro](#6-indentação-errada-que-não-gera-erro)
7. [Blocos não criam escopo](#7-blocos-não-criam-escopo)
8. [Correção das anotações](#8-correção-das-anotações)
9. [Configurando o VS Code](#9-configurando-o-vs-code)
10. [Comparação com Java e PHP](#10-comparação-com-java-e-php)
11. [Tabela-resumo](#11-tabela-resumo)

> Todos os resultados mostrados foram conferidos no Python 3.13. Os blocos de código podem ser rodados na ordem, num terminal (`python`) ou num arquivo `.py`.

---

## 1. O que é um bloco

**Bloco** é um grupo de instruções que pertence a uma mesma estrutura: o corpo de uma função, o que acontece **se** uma condição for verdadeira, o que se repete num laço. A linguagem precisa saber **onde o bloco começa e onde termina**.

**Exemplo cotidiano:** uma receita com subitens.

```text
Preparar o bolo:
    Misturar os ingredientes
    Se a massa estiver grossa:
        Acrescentar leite
    Levar ao forno
Servir
```

O recuo mostra que "Acrescentar leite" só acontece **se** a massa estiver grossa, que "Levar ao forno" faz parte do preparo e que "Servir" vem **depois** de tudo. Python usa exatamente essa forma visual como **regra da linguagem**.

---

## 2. Chaves × indentação

| | Java / PHP / JavaScript | Python |
|---|---|---|
| Início do bloco | `{` | `:` no fim da linha + próxima linha recuada |
| Fim do bloco | `}` | A linha seguinte **volta** ao recuo anterior |
| Indentação | Opcional (só estética) | **Obrigatória**: faz parte da sintaxe |
| O que define o bloco | As chaves | O nível de recuo |

```java
// Java: as chaves definem o bloco; o recuo é só para leitura humana
public void sacar(double valor) {
    if (this.saldo >= valor) {
        this.saldo -= valor;
    }
}
```

```python
# Python: o ":" abre o bloco e o recuo define o que pertence a ele
class Conta:
    def __init__(self, saldo):
        self.saldo = saldo

    def sacar(self, valor: float) -> None:
        if self.saldo >= valor:
            self.saldo -= valor


conta = Conta(500)
conta.sacar(200)
assert conta.saldo == 300
conta.sacar(1000)          # sem saldo: o bloco do if não executa
assert conta.saldo == 300
```

**A vantagem do modelo do Python:** em Java, o recuo pode **mentir**. O código pode parecer estar dentro de um `if` sem estar, porque quem decide são as chaves. Em Python, o que você **vê** é o que o programa **executa**.

---

## 3. Regras da indentação em Python

| Regra | Detalhe |
|---|---|
| `:` abre um bloco | Usado no fim de `def`, `class`, `if`, `elif`, `else`, `for`, `while`, `try`, `except`, `finally`, `with`, `match`/`case` |
| O bloco precisa ter **pelo menos uma** instrução | Para um bloco ainda sem conteúdo, use `pass` |
| Todas as linhas do bloco com o **mesmo recuo** | O recuo exato é contado em espaços |
| Voltar o recuo fecha o bloco | A linha seguinte com recuo menor já está fora |
| **4 espaços** por nível | Convenção da PEP 8 (guia de estilo oficial). A linguagem aceita outra quantidade, desde que seja consistente, mas 4 é o padrão do mercado |
| Não misturar tab e espaços | Gera `TabError` (seção 5) |
| Linhas em branco e comentários | Não contam para a indentação |
| Dentro de `()`, `[]`, `{}` | O recuo das linhas de continuação é livre |

```python
def depositar(saldo, valor):
    pass                         # bloco "vazio": pass não faz nada, mas é uma instrução válida


def calcular_total(
    preco,                       # dentro de parênteses, o recuo é livre
    quantidade,
):
    return preco * quantidade


assert calcular_total(10, 3) == 30
```

**Níveis de recuo:** cada estrutura dentro de outra soma um nível.

```python
def processar(valores):              # nível 0
    total = 0                        # nível 1 (4 espaços): corpo da função
    for valor in valores:            # nível 1
        if valor > 0:                # nível 2 (8 espaços): corpo do for
            total += valor           # nível 3 (12 espaços): corpo do if
    return total                     # nível 1: depois do for, ainda na função


assert processar([10, -5, 20]) == 30
```

---

## 4. Exemplo da aula: sacar

Código da aula (`00 - Fundamentos/identacao_blocos.py`, repositório da DIO):

```python
def sacar(valor):
    saldo = 500

    if saldo >= valor:
        print("valor sacado!")
        print("retire o seu dinheiro na boca do caixa.")

    print("Obrigado por ser nosso cliente, tenha um bom dia!")


def depositar(valor):
    saldo = 500
    saldo += valor


sacar(1000)
```

**Saída esperada:**

```text
Obrigado por ser nosso cliente, tenha um bom dia!
```

| Linha | Nível | Pertence a | Executa com `sacar(1000)`? |
|---|---|---|---|
| `saldo = 500` | 1 | Função `sacar` | Sim |
| `if saldo >= valor:` | 1 | Função `sacar` | Sim: `500 >= 1000` → `False` |
| `print("valor sacado!")` | 2 | Bloco do `if` | **Não** |
| `print("retire o seu dinheiro...")` | 2 | Bloco do `if` | **Não** |
| `print("Obrigado...")` | 1 | Função `sacar`, **depois** do `if` | Sim: roda sempre |

A mensagem de agradecimento está no nível 1, fora do `if`, por isso aparece com ou sem saque. Se ela estivesse no nível 2, só apareceria quando o saque desse certo.

**Observação sobre `depositar`:** a função altera a variável local `saldo` e não retorna nada. O resultado se perde ao fim da função, então ela não tem efeito. Isso não é um problema de indentação, mas de **escopo**: a aula foca só no recuo. A versão com classe da seção 2 guarda o saldo no objeto (`self.saldo`).

---

## 5. Erros de indentação

Como a indentação faz parte da sintaxe, erros nela impedem o programa de **começar**. O Python verifica o arquivo inteiro antes de executar a primeira linha.

| Erro | Mensagem (Python 3.13) | Causa | Exemplo |
|---|---|---|---|
| Bloco sem conteúdo | `IndentationError: expected an indented block after function definition on line 1` | Linha depois do `:` sem recuo | `def f():` + `return 1` na coluna 0 |
| Recuo sem motivo | `IndentationError: unexpected indent` | Linha recuada sem um `:` antes | `x = 1` + `    y = 2` |
| Recuo desalinhado | `IndentationError: unindent does not match any outer indentation level` | Voltou o recuo para uma posição que não corresponde a nenhum nível anterior | Linha com 6 espaços depois de níveis de 4 e 8 |
| Tab e espaços misturados | `TabError: inconsistent use of tabs and spaces in indentation` | Uma linha com tab e outra com espaços no mesmo bloco | Copiar código de fontes diferentes |
| Bloco só com comentário | `IndentationError: expected an indented block after 'if' statement on line 1` | Comentário não conta como instrução | `if True:` + `# nada` |

```python
erros = {
    "def f():\nreturn 1": IndentationError,
    "x = 1\n    y = 2": IndentationError,
    "def f():\n    if True:\n        a = 1\n      b = 2": IndentationError,
    "def f():\n    if True:\n\treturn 1": TabError,
    "if True:\n# nada\nx = 1": IndentationError,
}

for codigo, erro_esperado in erros.items():
    try:
        compile(codigo, "<teste>", "exec")      # compila sem executar
        raise AssertionError(f"deveria falhar: {codigo!r}")
    except erro_esperado:
        pass

assert issubclass(TabError, IndentationError) and issubclass(IndentationError, SyntaxError)
```

Hierarquia: `TabError` é um tipo de `IndentationError`, que por sua vez é um tipo de `SyntaxError`.

---

## 6. Indentação errada que não gera erro

Este é o caso mais perigoso: o código é **válido**, roda sem erro, mas faz outra coisa. Só um teste detecta.

### 6.1 `return` dentro do laço

```python
def somar_positivos_errado(valores):
    total = 0
    for valor in valores:
        if valor > 0:
            total += valor
        return total            # DEFEITO: recuado demais, retorna já na 1ª volta


def somar_positivos(valores):
    total = 0
    for valor in valores:
        if valor > 0:
            total += valor
    return total                # correto: depois do laço


assert somar_positivos_errado([10, 20, 30]) == 10    # parou no primeiro
assert somar_positivos([10, 20, 30]) == 60
```

### 6.2 Instrução que deveria ser condicional

```python
def sacar_errado(saldo, valor):
    if saldo >= valor:
        mensagem = "Saque aprovado"
    saldo -= valor                  # DEFEITO: fora do if, desconta sempre
    return saldo


def sacar_correto(saldo, valor):
    if saldo >= valor:
        saldo -= valor              # só desconta se houver saldo
    return saldo


assert sacar_errado(100, 500) == -400     # saldo negativo sem autorização
assert sacar_correto(100, 500) == 100
```

| Defeito | Sintoma | Teste que detecta |
|---|---|---|
| `return` dentro do laço | Processa só o primeiro item | Entrada com **mais de um** item |
| Linha fora do `if` | Ação executada mesmo quando a condição é falsa | Caso em que a condição é **falsa** |
| Linha dentro do `if` por engano | Ação deixa de acontecer no caminho normal | Caso em que a condição é **verdadeira** e caso em que é **falsa** |

**Lição para testes:** testar só o "caminho feliz" (saldo suficiente, lista com um item) não pega esses defeitos. Cada bloco condicional precisa de pelo menos um caso que **entre** nele e um que **não entre**: é o critério de **cobertura de decisão** (*branch coverage*).

---

## 7. Blocos não criam escopo

Em Java, uma variável declarada dentro de `{ }` só existe dentro daquele bloco. Em Python, `if`, `for`, `while` e `with` **não** criam escopo: só funções e classes criam.

```python
if True:
    criada_no_if = 10
assert criada_no_if == 10          # continua existindo depois do if

for i in range(3):
    pass
assert i == 2                      # a variável do for também continua existindo


def funcao():
    local = 1                      # funções criam escopo


try:
    local
    raise AssertionError("deveria ter lançado NameError")
except NameError:
    pass
```

| Estrutura | Cria escopo novo em Java? | Cria escopo novo em Python? |
|---|---|---|
| `if` / `else` | Sim | **Não** |
| `for` / `while` | Sim | **Não** |
| Função / método | Sim | Sim |
| Classe | Sim | Sim |

**Cuidado:** uma variável criada só dentro de um `if` não existe se o `if` não executar, e usá-la depois gera `NameError` (ou `UnboundLocalError` dentro de função). Defina um valor inicial antes do `if`.

---

## 8. Correção das anotações

| Anotação | Situação | Correção |
|---|---|---|
| "No clássico Java" com o exemplo `public function Sacar(int $saldo){ ... }` | ❌ Linguagem trocada | Essa sintaxe é de **PHP**: `function` e variáveis com `$` não existem em Java. Em Java: `public void sacar(double valor) { ... }` (seção 10) |
| "percemos", "utilizasse", "esse bloco" | Ortografia | percebemos, utiliza-se, esses blocos |
| "Para Python utiliza-se dois-pontos `:`, porém nada para fechar" | ✅ Correto | O bloco termina quando o recuo volta ao nível anterior |
| "utiliza quatro espaços" | ✅ Com ressalva | Quatro espaços é a **convenção** da PEP 8. A linguagem aceita outra quantidade se for consistente, mas o padrão do mercado é 4 |
| `def sacar(self, valor: float) -> None: if self.saldo => valor: self.saldo -= valor` em uma linha | ❌ `SyntaxError` | (1) `=>` não existe: o operador é `>=`. (2) Depois do `:` de um `def`, só podem vir instruções simples na mesma linha. Um `if` é uma instrução composta e precisa ir na linha de baixo, recuado (testado) |

Versão corrigida:

```python
class ContaCorrigida:
    def __init__(self, saldo):
        self.saldo = saldo

    def sacar(self, valor: float) -> None:
        if self.saldo >= valor:
            self.saldo -= valor


c = ContaCorrigida(300)
c.sacar(100)
assert c.saldo == 200
```

### 8.1 Instruções simples na mesma linha

```python
def dobrar(x): return x * 2          # permitido: return é instrução simples
if True: a = 1; b = 2                # permitido, mas desencorajado pela PEP 8

assert dobrar(4) == 8 and (a, b) == (1, 2)
```

| Na mesma linha do `:` | Permitido? |
|---|---|
| Instrução simples (`return`, atribuição, `print`, `pass`) | Sim, mas a PEP 8 recomenda evitar |
| Instrução composta (`if`, `for`, `while`, `def`, `try`) | **Não**: `SyntaxError` |

---

## 9. Configurando o VS Code

Configurações que evitam quase todos os erros da seção 5:

| Configuração | Valor | Efeito |
|---|---|---|
| `editor.insertSpaces` | `true` | A tecla Tab insere espaços |
| `editor.tabSize` | `4` | Cada nível tem 4 espaços |
| `editor.detectIndentation` | `false` | Não herda o recuo errado de arquivos copiados |
| `editor.renderWhitespace` | `"boundary"` | Mostra espaços e tabs como pontos e setas |
| Barra de status (canto inferior direito) | "Spaces: 4" | Mostra o padrão do arquivo atual. Clique para converter tabs em espaços |

Trecho do `settings.json` (no Windows: `Ctrl+Shift+P` → "Preferences: Open User Settings (JSON)"):

```json
{
  "[python]": {
    "editor.insertSpaces": true,
    "editor.tabSize": 4,
    "editor.detectIndentation": false
  },
  "editor.renderWhitespace": "boundary"
}
```

Atalhos úteis no VS Code (Windows):

| Ação | Atalho |
|---|---|
| Aumentar o recuo das linhas selecionadas | `Tab` ou `Ctrl+]` |
| Diminuir o recuo | `Shift+Tab` ou `Ctrl+[` |

Formatadores automáticos como o **Ruff** (`ruff format`) e o **Black** padronizam o recuo do arquivo inteiro e são usados na maioria dos projetos profissionais.

---

## 10. Comparação com Java e PHP

O mesmo método nas três linguagens:

```java
// Java
public void sacar(double valor) {
    if (this.saldo >= valor) {
        this.saldo -= valor;
    }
}
```

```php
<?php
// PHP
public function sacar(float $valor): void {
    if ($this->saldo >= $valor) {
        $this->saldo -= $valor;
    }
}
```

```python
# Python
def sacar(self, valor: float) -> None:
    if self.saldo >= valor:
        self.saldo -= valor
```

| Elemento | Java | PHP | Python |
|---|---|---|---|
| Declarar método | `public void sacar(...)` | `public function sacar(...)` | `def sacar(self, ...)` |
| Variáveis | `valor` | `$valor` | `valor` |
| Referência ao objeto | `this` (implícito) | `$this->` | `self` (parâmetro explícito) |
| Tipo do parâmetro | Obrigatório | Opcional (`float $valor`) | Opcional: só dica de tipo (`valor: float`) |
| Tipo de retorno | `void` | `: void` | `-> None` |
| Abrir e fechar bloco | `{` `}` | `{` `}` | `:` + recuo |
| Fim de instrução | `;` | `;` | Quebra de linha |
| Condição do `if` | Entre parênteses, obrigatório | Entre parênteses, obrigatório | Sem parênteses |
| Bloco cria escopo | Sim | Não (como Python) | Não |

---

## 11. Tabela-resumo

| Conceito | Em Python | Ponto-chave |
|---|---|---|
| Abrir bloco | `:` no fim da linha | Usado em `def`, `class`, `if`, `for`, `while`, `try`, `with`... |
| Corpo do bloco | Linhas recuadas | Mesmo recuo em todas |
| Fechar bloco | Voltar ao recuo anterior | Não existe `}` |
| Tamanho do recuo | 4 espaços | Convenção da PEP 8 |
| Bloco vazio | `pass` | Comentário não conta como instrução |
| Erros | `IndentationError`, `TabError` | Impedem o programa de começar |
| Recuo errado válido | `return` no laço, linha fora do `if` | Só testes detectam: cobrir os dois caminhos de cada decisão |
| Escopo | `if`/`for` não criam escopo | Só funções e classes criam |
| Instrução composta na mesma linha do `:` | Proibido | `def f(): if ...:` é `SyntaxError` |
| Editor | Tab insere 4 espaços | `insertSpaces`, `tabSize: 4`, `renderWhitespace` |

---

## Fontes

- Indentação, estrutura léxica (português): <https://docs.python.org/pt-br/3/reference/lexical_analysis.html#indentation>
- Instruções compostas, referência da linguagem (português): <https://docs.python.org/pt-br/3/reference/compound_stmts.html>
- PEP 8, guia de estilo (indentação e instruções compostas): <https://peps.python.org/pep-0008/#indentation>
- Configurações de edição do VS Code: <https://code.visualstudio.com/docs/editing/codebasics>
- Repositório de aulas da DIO, `00 - Fundamentos/identacao_blocos.py`: <https://github.com/digitalinnovationone/trilha-python-dio>