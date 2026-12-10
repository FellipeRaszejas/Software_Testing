# Métodos de Lista em Python

Este guia explica os métodos das listas, chamados com a sintaxe `lista.metodo()`, e as funções embutidas `len()` e `sorted()`, que funcionam com outras coleções. A maioria dos métodos altera a lista no lugar; a exceção é `copy()`, que cria outra lista.

Os exemplos executáveis estão nos arquivos `.py` desta mesma pasta.

## Sumário

1. [Métodos que alteram a lista](#1-métodos-que-alteram-a-lista)
   - [Exemplo cotidiano](#11-exemplo-cotidiano)
   - [`append()` e `extend()`](#12-append-e-extend)
   - [`insert()`, `pop()` e `remove()`](#13-insert-pop-e-remove)
   - [`index()` e `count()`](#14-index-e-count)
   - [`reverse()` e `sort()`](#15-reverse-e-sort)
   - [`clear()` e `copy()`](#16-clear-e-copy)
2. [Funções embutidas: `len()` e `sorted()`](#2-funções-embutidas-len-e-sorted)
   - [`sort()` versus `sorted()`](#21-sort-versus-sorted)
3. [Resumo](#3-resumo)

## 1. Métodos que alteram a lista

| Método | O que faz | Retorno | Erro possível |
|---|---|---|---|
| `append(item)` | Adiciona `item` ao final, como um único elemento | `None` | Nenhum |
| `extend(iteravel)` | Adiciona cada elemento do iterável ao final | `None` | Nenhum |
| `insert(indice, item)` | Insere `item` na posição informada | `None` | Nenhum |
| `pop([indice])` | Remove e devolve o elemento do índice (o último, sem argumento) | O elemento removido | `IndexError` |
| `remove(item)` | Remove a primeira ocorrência do **valor** `item` | `None` | `ValueError` |
| `reverse()` | Inverte a ordem dos elementos | `None` | Nenhum |
| `sort(key=..., reverse=...)` | Ordena os elementos | `None` | `TypeError` |
| `clear()` | Remove todos os elementos | `None` | Nenhum |
| `index(item)` | Retorna a posição da primeira ocorrência | Índice | `ValueError` |
| `count(item)` | Conta quantas vezes `item` aparece | Quantidade | Nenhum |
| `copy()` | Cria uma cópia rasa em uma nova lista | Nova lista | Nenhum |

`insert()` não estava no seu material original, mas completa a lista de métodos que adicionam itens.

### 1.1 Exemplo cotidiano

Pense em uma fila de casos de teste. Você adiciona um caso no fim (`append`), junta outra fila inteira ao final (`extend`), retira o último que já foi executado (`pop`) e reordena a fila por prioridade (`sort`). Cada operação muda a própria fila, sem criar uma fila nova.

### 1.2 `append()` e `extend()`

A diferença está no que entra na lista:

```python
casos = ["CT01", "CT02"]
casos.append(["CT03", "CT04"])   # ['CT01', 'CT02', ['CT03', 'CT04']]  -> sublista
```

```python
casos = ["CT01", "CT02"]
casos.extend(["CT03", "CT04"])   # ['CT01', 'CT02', 'CT03', 'CT04']  -> cada item separado
```

Com `append()`, o iterável inteiro entra como um único item. Com `extend()`, cada elemento é adicionado separadamente.

### 1.3 `insert()`, `pop()` e `remove()`

* `insert(indice, item)` coloca o item na posição informada. Os itens seguintes são empurrados para a direita.
* `pop(indice)` remove e devolve o item daquele índice. Sem argumento, remove o último. Em uma lista vazia, ou com índice inválido, lança `IndexError`.
* `remove(item)` procura o **valor** `item` e remove a primeira ocorrência. Ele não recebe um índice. Por isso, `lista.remove(0)` procura o valor `0`, e não o item da posição `0`. Se o valor não existir, lança `ValueError`.

Para remover por posição, use `pop(indice)` ou `del lista[indice]`.

### 1.4 `index()` e `count()`

* `index(item)` retorna a posição da primeira ocorrência. Se o item não estiver na lista, lança `ValueError`. Em testes, valide antes com `if item in lista:` ou trate a exceção com `try` e `except`.
* `count(item)` retorna quantas vezes o item aparece. Se não existir, retorna `0`, sem erro.

### 1.5 `reverse()` e `sort()`

Os dois alteram a própria lista e retornam `None`:

* `reverse()` inverte a ordem dos elementos. É diferente de `lista[::-1]`, que cria uma nova lista invertida e deixa a original intacta.
* `sort()` ordena os elementos. Por padrão, a ordem é crescente. Com `reverse=True`, é decrescente, e com `key=`, usa um critério próprio, como `key=len` ou `key=str.lower`.

Para ordenar, todos os elementos precisam ser comparáveis entre si. Misturar `int` e `str` na mesma lista gera `TypeError`.

### 1.6 `clear()` e `copy()`

* `clear()` esvazia a lista. Ela continua existindo, mas com `len` igual a `0`.
* `copy()` cria uma cópia rasa (*shallow copy*) em uma nova lista. Alterar a cópia com `append()`, por exemplo, não afeta a original. Porém, se a lista contiver objetos mutáveis, como outras listas, esses objetos continuam compartilhados entre as duas.

```python
original = [[1], 2]
copia = original.copy()
copia[0].append(9)
print(original)  # [[1, 9], 2]: a sublista é compartilhada
```

## 2. Funções embutidas: `len()` e `sorted()`

Essas funções não pertencem só às listas. Elas funcionam com qualquer coleção.

| Função | O que faz | Exemplo | Resultado |
|---|---|---|---|
| `len(colecao)` | Retorna a quantidade de elementos | `len([10, 20, 30])` | `3` |
| `sorted(iteravel, key=..., reverse=...)` | Retorna uma **nova** lista ordenada | `sorted((3, 1, 2))` | `[1, 2, 3]` |

`len()` funciona com listas, strings, tuplas e dicionários. `sorted()` aceita qualquer iterável, inclusive tuplas, strings e geradores.

### 2.1 `sort()` versus `sorted()`

A diferença principal está no que acontece com a coleção original:

| Operação | Altera a original? | Retorna |
|---|---|---|
| `lista.sort()` | Sim | `None` |
| `sorted(lista)` | Não | Uma nova lista ordenada |

Por isso, `sorted()` é útil quando você precisa da lista ordenada, mas quer manter a original para outras verificações.

## 3. Resumo

| Operação | Sintaxe | Resultado |
|---|---|---|
| Adicionar item | `lista.append(valor)` | Acrescenta `valor` ao final |
| Adicionar vários | `lista.extend(iteravel)` | Acrescenta cada elemento |
| Inserir em posição | `lista.insert(indice, valor)` | Insere no índice |
| Remover e devolver | `lista.pop(indice)` | Devolve e remove o item |
| Remover por valor | `lista.remove(valor)` | Remove a primeira ocorrência |
| Posição de um valor | `lista.index(valor)` | Índice da primeira ocorrência |
| Contar ocorrências | `lista.count(valor)` | Quantidade de vezes |
| Inverter no lugar | `lista.reverse()` | Ordem invertida |
| Ordenar no lugar | `lista.sort()` | Lista ordenada |
| Esvaziar | `lista.clear()` | Lista vazia |
| Cópia rasa | `lista.copy()` | Nova lista com os mesmos itens |
| Tamanho | `len(lista)` | Quantidade de elementos |
| Ordenar sem alterar | `sorted(lista)` | Nova lista ordenada |