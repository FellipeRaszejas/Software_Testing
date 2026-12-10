# Listas em Python

Este guia explica como criar listas em Python, como acessar seus itens por índice (positivo e negativo), como trabalhar com listas aninhadas e como percorrer uma lista e adicionar itens com `append()`. Os exemplos executáveis estão em arquivos `.py` nesta mesma pasta.

## Sumário

1. [Criando listas](#1-criando-listas)
   - [Colchetes](#11-colchetes)
   - [Construtor `list()`](#12-construtor-list)
   - [Lista com tipos misturados](#13-lista-com-tipos-misturados)
2. [Acesso direto por índice](#2-acesso-direto-por-índice)
   - [Índices positivos](#21-índices-positivos)
   - [Índices negativos](#22-índices-negativos)
   - [Exemplo cotidiano](#23-exemplo-cotidiano)
   - [Cuidado com `IndexError`](#24-cuidado-com-indexerror)
3. [Listas aninhadas](#3-listas-aninhadas)
4. [Percorrer a lista e usar `append()`](#4-percorrer-a-lista-e-usar-append)
   - [Erros no código original](#41-erros-no-código-original)
   - [Forma correta](#42-forma-correta)
5. [Resumo](#5-resumo)

## 1. Criando listas

Uma lista (`list`) armazena itens em sequência. Ela aceita qualquer tipo de dado, e os itens podem ser de tipos diferentes. Em outras linguagens, essa estrutura costuma aparecer como *array*.

### 1.1 Colchetes

Os itens são separados por vírgula dentro de colchetes. Sem itens, a lista é vazia:

```python
frutas = ["laranja", "maçã", "uva"]
vazia = []
```

### 1.2 Construtor `list()`

O construtor `list()` converte qualquer iterável em lista:

```python
letras = list("python")          # ['p', 'y', 't', 'h', 'o', 'n']
numeros = list(range(10))        # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
```

Cada caractere de uma string vira um item separado. A função `range(10)` gera os números de `0` a `9`, e `list()` os transforma em uma lista.

### 1.3 Lista com tipos misturados

```python
carro = ["Ferrari", "F8", 4200000, 2020, 2900, "São Paulo", True]
```

Essa lista tem texto, números e um booleano. Cada item mantém o seu tipo.

## 2. Acesso direto por índice

Para acessar um item, use o índice entre colchetes.

### 2.1 Índices positivos

O primeiro item fica no índice `0`. Os índices seguintes aumentam de um em um:

| Índice | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Item | `"Ferrari"` | `"F8"` | `4200000` | `2020` | `2900` | `"São Paulo"` | `True` |

Assim, `carro[0]` é `"Ferrari"`, e `carro[5]` é `"São Paulo"`.

### 2.2 Índices negativos

Os índices negativos contam de trás para frente. `-1` é o último item, `-2` é o penúltimo, e assim por diante:

| Índice | -7 | -6 | -5 | -4 | -3 | -2 | -1 |
|---|---|---|---|---|---|---|---|
| Item | `"Ferrari"` | `"F8"` | `4200000` | `2020` | `2900` | `"São Paulo"` | `True` |

Por isso, `carro[-1]` é `True`, e `carro[-3]` é `2900`.

### 2.3 Exemplo cotidiano

Pense em uma fila de atendimento. O primeiro da fila é o número 1 para quem chega, mas para quem está no fim da fila, é mais fácil contar "o último", "o penúltimo" e assim por diante. Os índices positivos contam a partir da frente, e os negativos, a partir do fim.

### 2.4 Cuidado com `IndexError`

Uma lista de 7 itens tem índices de `0` a `6`. Acessar `carro[9]` lança:

```text
IndexError: list index out of range
```

Em testes, acessar um índice fora do limite é um cenário clássico de fronteira e de erro. Para tratar a falha, use `try` e `except IndexError`.

## 3. Listas aninhadas

Uma lista pode conter outras listas. Esse formato forma estruturas com linhas e colunas, como uma matriz, ou dados aninhados, como os que vêm de uma API ou de um payload de teste:

```python
matriz = [
    [1, "a", 2],    # índice 0
    ["b", 3, 4],    # índice 1
    [6, 5, "c"],    # índice 2
]
```

Para acessar um elemento, use dois índices: o primeiro escolhe a linha, e o segundo escolhe a coluna.

| Expressão | Resultado | O que acessa |
|---|---|---|
| `matriz[0]` | `[1, "a", 2]` | A linha inteira de índice 0 |
| `matriz[0][0]` | `1` | Linha 0, coluna 0 |
| `matriz[0][-1]` | `2` | Último elemento da linha 0 |
| `matriz[-1][-1]` | `"c"` | Último elemento da última linha |

## 4. Percorrer a lista e usar `append()`

O `for` percorre a lista item por item. Para guardar itens em uma nova lista, use o método `append()`, que adiciona um valor ao final da lista.

### 4.1 Erros no código original

O trecho original tinha três problemas:

1. **Nome reutilizado:** `fiate` era uma string dentro de `carros` e depois virou `fiate = []`. Reutilizar um nome para coisas diferentes atrapalha a leitura do código.
2. **`fiate(...)` não é uma função:** `fiate` é uma lista. Chamar uma lista com parênteses gera `TypeError: 'list' object is not callable`.
3. **`carros[2].append` não existe:** `carros[2]` é a string `"uno com escada"`, e strings não têm o método `append()`. O Python avalia o argumento antes de chamar `fiate`, então essa falha aparece primeiro, como `AttributeError: 'str' object has no attribute 'append'`. Só depois de corrigir essa parte o erro do item 2 apareceria.

### 4.2 Forma correta

Para adicionar um item a uma lista, chame o método sobre a própria lista, passando o valor:

```python
selecionados = []
for carro in carros:
    if "uno" in carro.lower():
        selecionados.append(carro)
```

Aqui `selecionados.append(carro)` adiciona cada carro que atende à condição. A lista original, `carros`, não é alterada.

## 5. Resumo

| Operação | Sintaxe | Resultado |
|---|---|---|
| Criar com colchetes | `["a", "b"]` | Lista com dois itens |
| Lista vazia | `[]` | Lista sem itens |
| Converter iterável | `list("python")` | `['p', 'y', 't', 'h', 'o', 'n']` |
| Índice positivo | `lista[0]` | Primeiro item |
| Índice negativo | `lista[-1]` | Último item |
| Lista aninhada | `matriz[0][-1]` | Último item da primeira linha |
| Adicionar item | `lista.append(valor)` | Acrescenta `valor` ao final |