# Argumentos em Python: `*args`, `**kwargs` e Keyword-only

Este guia explica três recursos para receber argumentos em funções Python: `*args` (argumentos posicionais variáveis), `**kwargs` (argumentos nomeados variáveis) e o `*` isolado, que obriga os parâmetros seguintes a serem informados pelo nome. O exemplo principal é uma função que organiza e imprime um poema.

## Sumário

1. [Exemplo principal: `exibir_poema()`](#1-exemplo-principal-exibir_poema)
2. [Entendendo a função linha por linha](#2-entendendo-a-função-linha-por-linha)
   - [Linha 1: a definição](#21-linha-1-a-definição)
   - [Linha 2: `join()`](#22-linha-2-join)
   - [Linha 3: organização dos metadados](#23-linha-3-organização-dos-metadados)
   - [Linha 4: montagem da mensagem](#24-linha-4-montagem-da-mensagem)
   - [Linha 5: exibição](#25-linha-5-exibição)
3. [*args e **kwargs na prática](#3-args-e-kwargs-na-prática)
4. [Keyword-only: o `*` isolado](#4-keyword-only-o--isolado)
   - [Por que usar keyword-only](#41-por-que-usar-keyword-only)
   - [Comparando os três casos](#42-comparando-os-três-casos)
   - [`*` isolado não é `*args`](#43-isolado-não-é-args)
5. [Exercício de fixação](#5-exercício-de-fixação)
6. [Resumo](#6-resumo)

## 1. Exemplo principal: `exibir_poema()`

A função `exibir_poema()` recebe um título, várias frases e informações adicionais. Depois, organiza tudo em um único texto e imprime o resultado.

```python
def exibir_poema(data_extenso, *args, **kwargs):
    # Junta todas as frases em um único texto
    texto = "\n".join(args)

    # Organiza os metadados
    meta_dados = "\n".join(
        [f"{chave.title()}: {valor}" for chave, valor in kwargs.items()]
    )

    # Monta a mensagem final
    mensagem = f"{data_extenso}\n\n{texto}\n\n{meta_dados}"
    print(mensagem)


exibir_poema(
    "Zen of Python",
    "Beautiful is better than ugly.",
    "Explicit is better than implicit.",
    "Simple is better than complex.",
    "Complex is better than complicated.",
    "Flat is better than nested.",
    "Sparse is better than dense.",
    "Readability counts.",
    "Special cases aren't special enough to break the rules.",
    "Although practicality beats purity.",
    "Errors should never pass silently.",
    "Unless explicitly silenced.",
    "In the face of ambiguity, refuse the temptation to guess.",
    "There should be one-- and preferably only one --obvious way to do it.",
    "Although that way may not be obvious at first unless you're Dutch.",
    "Now is better than never.",
    "Although never is often better than *right* now.",
    autor="Python",
    categoria="Programação",
    idioma="Inglês",
)
```

Os metadados `autor`, `categoria` e `idioma` foram acrescentados à chamada para demonstrar o funcionamento do `**kwargs`.

## 2. Entendendo a função linha por linha

### 2.1 Linha 1: a definição

```python
def exibir_poema(data_extenso, *args, **kwargs):
```

A função recebe três formas de argumentos:

| Parâmetro | Recebe |
|---|---|
| `data_extenso` | O primeiro argumento posicional |
| `*args` | Os demais argumentos posicionais, em uma tupla |
| `**kwargs` | Os argumentos nomeados, em um dicionário |

Veja uma chamada menor:

```python
exibir_poema(
    "Zen of Python",
    "Beautiful is better than ugly.",
    "Explicit is better than implicit.",
    autor="Python",
)
```

Nessa chamada:

* `data_extenso` recebe `"Zen of Python"`;
* `args` recebe a tupla com as duas frases;
* `kwargs` recebe o dicionário `{"autor": "Python"}`.

### 2.2 Linha 2: `join()`

```python
texto = "\n".join(args)
```

O método `join()` une vários textos usando um separador. Aqui o separador é `\n`, a quebra de linha:

```python
frases = ["Olá", "Estou aprendendo Python", "Tudo bem?"]
texto = "\n".join(frases)
print(texto)
```

Resultado:

```text
Olá
Estou aprendendo Python
Tudo bem?
```

### 2.3 Linha 3: organização dos metadados

```python
meta_dados = "\n".join(
    [f"{chave.title()}: {valor}" for chave, valor in kwargs.items()]
)
```

Essa é a linha mais complexa. Ela pode ser dividida em partes:

**`kwargs.items()`** percorre os pares chave e valor de um dicionário:

```python
pessoa = {"nome": "Fellipe", "profissao": "Programador"}
print(pessoa.items())  # dict_items([('nome', 'Fellipe'), ('profissao', 'Programador')])
```

**`for chave, valor in kwargs.items()`** percorre o dicionário e distribui cada par entre duas variáveis: `chave` recebe o nome da propriedade, e `valor` recebe o conteúdo.

**`f"{chave.title()}: {valor}"`** monta o texto de cada linha. O método `.title()` coloca em maiúscula a primeira letra de cada palavra:

```python
print("categoria".title())  # Categoria
```

**`[... for chave, valor in kwargs.items()]`** é uma *list comprehension*: uma forma compacta de criar uma lista com um laço `for`.

### 2.4 Linha 4: montagem da mensagem

```python
mensagem = f"{data_extenso}\n\n{texto}\n\n{meta_dados}"
```

A f-string junta as três partes: o título, o poema e os metadados. Os `\n\n` criam uma linha em branco entre elas.

### 2.5 Linha 5: exibição

```python
print(mensagem)
```

A mensagem completa é impressa.

## 3. *args e **kwargs na prática

`*args` recebe argumentos posicionais e entrega uma **tupla**:

```python
def exemplo(*args):
    print(args)

exemplo("Python", "Java", "PHP")  # ('Python', 'Java', 'PHP')
```

`**kwargs` recebe argumentos nomeados e entrega um **dicionário**:

```python
def exemplo(**kwargs):
    print(kwargs)

exemplo(nome="Fellipe", idade=28)  # {'nome': 'Fellipe', 'idade': 28}
```

## 4. Keyword-only: o `*` isolado

Keyword-only são argumentos que só podem ser informados pelo nome, no formato `chave=valor`. Eles são definidos depois de um `*` isolado, que não recebe valor.

```python
def criar_carro(*, modelo, ano, placa, marca, motor, combustivel):
    print(modelo, ano, placa, marca, motor, combustivel)


# Válido: todos os argumentos são nomeados
criar_carro(
    modelo="Palio",
    ano=1999,
    placa="ABC-1234",
    marca="Fiat",
    motor="1.0",
    combustivel="Gasolina",
)
```

Passar valores sem nome, mesmo que a ordem esteja certa, gera erro. Nesse caso, Python informa que a função não aceita argumentos posicionais:

```python
# Inválido: argumentos posicionais não são aceitos
criar_carro("Palio", 1999, "ABC-1234", marca="Fiat", motor="1.0", combustivel="Gasolina")
# TypeError: criar_carro() takes 0 positional arguments but 3 positional arguments (and 3 keyword-only arguments) were given
```

### 4.1 Por que usar keyword-only

Imagine uma função com muitos parâmetros do mesmo tipo:

```python
def criar_carro(modelo, ano, placa, marca, motor, combustivel):
    ...

criar_carro("Palio", 1999, "ABC-1234", "Fiat", "1.0", "Gasolina")
```

Nessa chamada, fica difícil saber qual valor corresponde a cada parâmetro. Com keyword-only, cada valor aparece com o nome do campo:

```python
criar_carro(
    modelo="Palio",
    ano=1999,
    placa="ABC-1234",
    marca="Fiat",
    motor="1.0",
    combustivel="Gasolina",
)
```

O código fica mais explícito, e a chance de trocar dois valores por engano diminui.

### 4.2 Comparando os três casos

```python
# Argumentos posicionais
def exemplo1(nome, idade):
    print(nome, idade)

exemplo1("Fellipe", 28)

# Argumentos nomeados (também aceitam posicionais)
def exemplo2(nome, idade):
    print(nome, idade)

exemplo2(nome="Fellipe", idade=28)

# Argumentos exclusivamente nomeados
def exemplo3(*, nome, idade):
    print(nome, idade)

exemplo3(nome="Fellipe", idade=28)
```

### 4.3 `*` isolado não é `*args`

Os dois usam o asterisco, mas com funções diferentes:

* `*args` **recebe** argumentos posicionais extras, em uma tupla.
* O `*` isolado **não recebe nada**. Ele funciona como separador: tudo depois dele precisa ser informado pelo nome.

```python
def exemplo(*args):
    print(args)  # recebe os argumentos posicionais

def exemplo(*, nome, idade):
    print(nome, idade)  # o * só separa os parâmetros
```

## 5. Exercício de fixação

Considere a função abaixo:

```python
def cadastrar(nome, *, idade, cidade="São Paulo"):
    print(nome, idade, cidade)
```

Quais das chamadas são válidas?

1. `cadastrar("Ana", idade=20)`
2. `cadastrar("Ana", 20)`
3. `cadastrar(nome="Ana", idade=20, cidade="Recife")`

Resposta: as chamadas 1 e 3 são válidas. A chamada 2 gera `TypeError`, porque `idade` vem depois do `*` e precisa ser informado pelo nome. O parâmetro `nome` pode ser passado de qualquer forma, porque ele vem antes do `*`.

*Observação: o enunciado original do exercício estava incompleto. A função e as chamadas acima foram acrescentados para completá-lo.*

## 6. Resumo

| Recurso | Para que serve | Recebe como |
|---|---|---|
| `param` | Argumento comum | Posicional ou nomeado |
| `*args` | Vários argumentos posicionais | Tupla |
| `**kwargs` | Vários argumentos nomeados | Dicionário |
| `*` isolado | Obriga os parâmetros seguintes a serem nomeados | Não recebe nada, só separa |
| `param=valor` | Valor padrão | Opcional na chamada |