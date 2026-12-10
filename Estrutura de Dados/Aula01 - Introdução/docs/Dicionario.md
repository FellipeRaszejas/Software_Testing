# Dicionário em Python (`dict`)

Este guia explica o que é um dicionário em Python, como criar, ler, adicionar e atualizar seus campos, e por que ele é a estrutura mais usada para representar registros, respostas de API e payloads de teste. Também compara o `dict` com o JSON.

## Sumário

1. [O que é um dicionário](#1-o-que-é-um-dicionário)
   - [Chave e valor](#11-chave-e-valor)
   - [Dicionário e JSON](#12-dicionário-e-json)
2. [Dicionário em Python versus JSON](#2-dicionário-em-python-versus-json)
   - [Conversão com `json`](#21-conversão-com-json)
3. [Linha por linha do exemplo](#3-linha-por-linha-do-exemplo)
   - [Linha 1: criando com `{}`](#31-linha-1-criando-com-)
   - [Linha 2: criando com `dict(...)`](#32-linha-2-criando-com-dict)
   - [Linha 3: adicionando ou atualizando um campo](#33-linha-3-adicionando-ou-atualizando-um-campo)
4. [Uso em teste de software](#4-uso-em-teste-de-software)
5. [Por que escolher um dicionário](#5-por-que-escolher-um-dicionário)
6. [Quando outras estruturas fazem mais sentido](#6-quando-outras-estruturas-fazem-mais-sentido)
7. [Código prático](#7-código-prático)
8. [Resumo](#8-resumo)

## 1. O que é um dicionário

Uma lista guarda itens por posição numérica, como gavetas numeradas (`0`, `1`, `2`...). Um dicionário guarda informações ligando uma **chave** a um **valor**, no formato `chave: valor`.

![Infográfico comparando dicionário em Python e JSON: um livro em que a palavra (chave) leva ao significado (valor), etiquetas com nome, idade e cidade, e a representação em formato JSON usada em APIs](imagens/dicionario-vs-json-infografico.jpeg)

*Um dicionário funciona como uma etiqueta com o nome do campo e o conteúdo dele, ou como um dicionário de livro em que você procura uma palavra e encontra o significado.*

### 1.1 Chave e valor

* **Chave (key):** identifica o dado, como `"nome"`, `"idade"` ou `"cidade"`. Em geral, usa-se `str`, ou outros tipos imutáveis, como `int` ou `tuple`. As chaves não se repetem dentro do mesmo dicionário.
* **Valor (value):** é a informação guardada, como `"João"`, `30` ou `"São Paulo"`. Pode ser de qualquer tipo: `str`, `int`, `float`, `bool`, `list`, outro `dict` etc.

### 1.2 Dicionário e JSON

Em Python, o dicionário é muito parecido com um JSON ou com o objeto de resposta de uma API ou de um formulário. Essa semelhança é o motivo pelo qual ele é tão usado em testes de API.

## 2. Dicionário em Python versus JSON

O dicionário existe na memória do programa Python. O JSON é um formato de texto, usado para trocar dados entre sistemas.

![Tabela comparando dicionário em Python e JSON em cinco aspectos: natureza, aspas nas chaves, chaves permitidas, booleanos e nulos, e conversão em Python](imagens/dicionario-vs-json-tabela.png)

*Principais diferenças entre `dict` e JSON. A regra mais importante é que o JSON exige aspas duplas e aceita só tipos básicos.*

| Aspecto | Dicionário (`dict`) | JSON |
|---|---|---|
| Natureza | Estrutura nativa na memória do programa | Texto, usado para troca de dados entre sistemas |
| Aspas nas chaves | Aceita aspas simples ou duplas | Exige sempre aspas duplas |
| Chaves permitidas | Qualquer objeto imutável (`str`, `int`, `float`, `tuple` de imutáveis) | Apenas `str` |
| Booleanos e nulos | `True`, `False` e `None` | `true`, `false` e `null`, em minúsculas |
| Tipos aceitos | Funções, classes, conjuntos e objetos | Objeto, array, string, número, booleano e `null` |

### 2.1 Conversão com `json`

Para converter entre os dois formatos, use o módulo `json`:

* `json.dumps(dicionario)` transforma o `dict` em texto JSON.
* `json.loads(texto)` transforma o texto JSON em `dict`.

```python
import json

pessoa = {"nome": "João", "idade": 31}
texto = json.dumps(pessoa, ensure_ascii=False)  # '{"nome": "João", "idade": 31}'
de_volta = json.loads(texto)                     # {'nome': 'João', 'idade': 31}
```

O argumento `ensure_ascii=False` mantém os acentos. Sem ele, `json.dumps` escreve `João` como `Jo\u00e3o`.

## 3. Linha por linha do exemplo

### 3.1 Linha 1: criando com `{}`

```python
pessoa = {"nome": "João", "idade": 30, "cidade": "São Paulo"}
```

* As chaves `{ ... }` criam um dicionário.
* Cada par tem a chave à esquerda de `:` e o valor à direita, separados por vírgula:
  * `"nome"` → `"João"`
  * `"idade"` → `30`
  * `"cidade"` → `"São Paulo"`
* Um `{}` vazio cria um dicionário vazio. Para um conjunto vazio, use `set()`.

### 3.2 Linha 2: criando com `dict(...)`

```python
pessoa = dict(nome="João", idade=30, cidade="São Paulo")
```

Essa linha cria o mesmo dicionário da linha 1, mas com a função `dict(...)`. A diferença visual é que, no `dict(nome=...)`, o nome da chave é escrito sem aspas. O Python transforma `nome` na chave `"nome"`.

Como a variável `pessoa` recebe um novo valor, o dicionário anterior é substituído por este.

### 3.3 Linha 3: adicionando ou atualizando um campo

```python
pessoa["telefone"] = "1234-5678"
```

O Python decide entre criar e atualizar pela presença da chave:

* se `"telefone"` não existe, o par é criado;
* se `"idade"` já existe, `pessoa["idade"] = 31` atualiza o valor.

Atenção: **ler** uma chave que não existe gera `KeyError`, como em `pessoa["cpf"]`. Já **atribuir** com `=` cria a chave normalmente.

## 4. Uso em teste de software

Em testes de API, payloads, massas de dados e mocks, o dicionário é o formato mais comum:

* **Payload de requisição ou resposta:** `payload = {"usuario": "qa", "ativo": True}` representa o JSON que a API recebe ou devolve.
* **Caso base com variações:** monte um payload válido e altere uma chave para testar um cenário, como `payload["idade"] = -1` para testar uma validação de entrada.
* **Verificação de campos:** `assert resposta["status"] == "ok"` confere um campo específico, e `assert "token" in resposta` verifica se a chave existe. Lembre que `in` em um `dict` procura nas chaves, e não nos valores.

## 5. Por que escolher um dicionário

* **Acesso por nome, sem depender de posição:** em listas e tuplas, você precisa lembrar o índice, como `lista[2]`, e o código quebra se a ordem mudar. No dicionário, o acesso é pelo significado do campo, como `pessoa["cidade"]`.
* **Modelagem de registros:** um usuário, uma resposta de API ou uma massa de teste tem campos nomeados. O `dict` espelha esses campos e facilita montar variações alterando uma chave.
* **Busca rápida por chave:** verificar se uma chave existe com `"telefone" in pessoa`, ou buscar um valor pela chave, é direto. Não é preciso percorrer o conjunto item por item.
* **Flexibilidade:** `pessoa["telefone"] = "1234-5678"` cria ou atualiza campos dinamicamente, útil para simular campos opcionais durante um fluxo de teste.

## 6. Quando outras estruturas fazem mais sentido

* **Lista (`list`):** quando a ordem importa, há itens repetidos ou você trabalha com uma sequência do mesmo tipo, como uma lista de IDs ou de passos. Veja os métodos de lista em [Métodos.md](Métodos.md).
* **Tupla (`tuple`):** quando os dados são fixos e a posição tem um papel claro, como coordenadas `(x, y)` ou pares `(entrada, esperado)`. Veja [Tuplas.md](Tuplas.md).
* **Conjunto (`set`):** quando o foco é a unicidade e as operações de conjuntos, como união, interseção e diferença, sem a relação `chave: valor`. Veja [Conjuntos.md](Conjuntos.md).

A imagem abaixo mostra a estrutura de pastas da aula. Os documentos de Conjuntos, Tuplas e Métodos ficam na mesma pasta `docs`, junto com este `Dicionario.md`. Os links acima assumem essa mesma organização.

![Estrutura de pastas do VS Code com a aula de estrutura de dados: a pasta docs contém Acesso a dados, Conjuntos, Dicionario, Métodos e Tuplas, e as aulas seguintes têm suas próprias pastas docs e scripts](imagens/estrutura-pastas-aulas.png)

*Estrutura de pastas da aula: cada aula tem uma pasta `docs` com os documentos e uma pasta `scripts` com o código.*

## 7. Código prático

O código abaixo pode ser executado no terminal ou no REPL. Ele cobre criação, adição, atualização, verificação de chaves e leitura segura com `.get()`.

```python
# 1. Criação com chaves {}
pessoa = {"nome": "João", "idade": 30, "cidade": "São Paulo"}
print("1) Criado com {}:", pessoa)

# 2. Criação com dict(...)
pessoa = dict(nome="João", idade=30, cidade="São Paulo")
print("2) Recriado com dict():", pessoa)

# 3. Adicionando uma nova chave ("telefone") e atualizando uma existente ("idade")
pessoa["telefone"] = "1234-5678"
pessoa["idade"] = 31
print("3) Após adicionar telefone e atualizar idade:", pessoa)

# 4. Acessando valores por chave e verificando se a chave existe
print("Nome:", pessoa["nome"])
print("Tem a chave 'telefone'?", "telefone" in pessoa)
print("Tem a chave 'cpf'?", "cpf" in pessoa)

# 5. Evitando KeyError ao ler uma chave que pode não existir (.get())
print("CPF com .get():", pessoa.get("cpf"))  # None se não existir
print("CPF com padrão:", pessoa.get("cpf", "Não informado"))
```

## 8. Resumo

| Operação | Sintaxe | Resultado |
|---|---|---|
| Criar com chaves | `{"nome": "João"}` | Dicionário com um par |
| Criar com `dict()` | `dict(nome="João")` | O mesmo dicionário, sem aspas no nome da chave |
| Ler um valor | `pessoa["nome"]` | `"João"`, ou `KeyError` se a chave não existir |
| Ler com padrão | `pessoa.get("cpf", "x")` | Valor padrão, sem erro |
| Adicionar ou atualizar | `pessoa["telefone"] = "..."` | Cria ou altera o campo |
| Verificar chave | `"telefone" in pessoa` | `True` ou `False` |
| Converter para texto | `json.dumps(pessoa)` | Texto JSON |
| Converter de texto | `json.loads(texto)` | `dict` |