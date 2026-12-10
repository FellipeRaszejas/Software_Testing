# Conjuntos (`set`) em Python

Este guia explica o que é um conjunto (`set`) em Python, como ele remove duplicados, como funcionam as operações entre dois conjuntos (união, interseção, diferença e diferença simétrica) e quais métodos modificam ou consultam um conjunto. As ilustrações mostram as operações com diagramas de Venn, em estilo 2D e realista, onde o conceito se aplica.

## Sumário

1. [O que é um `set`](#1-o-que-é-um-set)
   - [Remover duplicados](#11-remover-duplicados)
   - [Pegadinha: string inteira versus caracteres](#12-pegadinha-string-inteira-versus-caracteres)
   - [Conjunto vazio](#13-conjunto-vazio)
2. [Operações entre conjuntos](#2-operações-entre-conjuntos)
   - [Exemplo cotidiano](#21-exemplo-cotidiano)
   - [União](#22-união)
   - [Interseção](#23-interseção)
   - [Diferença A − B](#24-diferença-a--b)
   - [Diferença B − A](#25-diferença-b--a)
   - [Diferença simétrica](#26-diferença-simétrica)
   - [Superconjunto e subconjunto](#27-superconjunto-e-subconjunto)
   - [Conjuntos disjuntos](#28-conjuntos-disjuntos)
3. [Métodos de modificação e consulta](#3-métodos-de-modificação-e-consulta)
   - [`add()` e `discard()`](#31-add-e-discard)
   - [`remove()` versus `discard()`](#32-remove-versus-discard)
   - [`pop()`, `copy()` e `clear()`](#33-pop-copy-e-clear)
4. [Uso em teste de software](#4-uso-em-teste-de-software)
5. [Código de exemplo](#5-código-de-exemplo)
6. [Resumo](#6-resumo)

## 1. O que é um `set`

Um conjunto (`set`) é uma coleção de elementos **únicos**. Ele nunca guarda dois itens iguais, e não garante ordem de inserção. Por isso, não aceita indexação: `meu_set[0]` gera `TypeError`.

### 1.1 Remover duplicados

Passar uma lista para `set()` elimina os itens repetidos. Se você precisar voltar para lista, use `list(set(lista))`, sabendo que a ordem original pode mudar:

```python
lista_com_duplicados = ["CT01", "CT02", "CT01", "CT03", "CT02"]
unicos = set(lista_com_duplicados)  # {'CT01', 'CT02', 'CT03'} em ordem arbitrária
```

### 1.2 Pegadinha: string inteira versus caracteres

Ao passar uma string para `set()`, o Python a trata como um iterável de caracteres:

```python
set("banana")    # {'b', 'a', 'n'}: cada letra vira um elemento
set(["banana"])  # {'banana'}: a string inteira é um único elemento
set(("banana",)) # {'banana'}: o mesmo, usando uma tupla de um elemento
```

Para manter a palavra inteira, coloque-a dentro de uma lista ou de uma tupla. Lembre que `("banana")` não é tupla, porque sem vírgula os parênteses são só agrupamento. Para tupla de um elemento, use a vírgula: `("banana",)`.

### 1.3 Conjunto vazio

Use sempre `set()` para criar um conjunto vazio. A forma `{}` cria um dicionário vazio (`dict`), e não um conjunto.

## 2. Operações entre conjuntos

Considere dois conjuntos, A e B. As operações abaixo comparam os elementos de A e de B, sem depender da ordem.

### 2.1 Exemplo cotidiano

Pense em duas turmas. A turma A tem alunos inscritos em Python, e a turma B tem alunos inscritos em SQL. A união mostra todos os alunos que fazem pelo menos uma das disciplinas. A interseção mostra os que fazem as duas. A diferença mostra quem faz só uma delas. Esse raciocínio é parecido com o de joins em SQL, mas as definições exatas são as do Python, mostradas abaixo.

### 2.2 União

Junta os elementos de A e de B, sem duplicatas. Pode ser escrita como `A.union(B)` ou `A | B`.

<img src="imagens/uniao-a-b-2d.jpeg" alt="Diagrama de Venn 2D com os conjuntos A e B totalmente preenchidos em azul, representando a união" width="20%">

*Diagrama 2D da união: tudo o que está em A ou em B.*

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
a | b  # {1, 2, 3, 4, 5, 6}
```

### 2.3 Interseção

Retorna apenas os elementos que estão em A e em B ao mesmo tempo. Pode ser escrita como `A.intersection(B)` ou `A & B`.

<table>
<tr>
<td align="center"><img src="imagens/intersecao-a-b-2d.jpeg" alt="Diagrama de Venn 2D com apenas a região comum entre A e B preenchida em azul, representando a interseção" width="20%"><br><em>Diagrama 2D: somente a parte compartilhada.</em></td>
<td align="center"><img src="imagens/intersecao-a-b-realista.jpeg" alt="Duas bolas de pelúcia brancas com uma faixa azul no meio, representando a parte comum entre dois conjuntos" width="20%"><br><em>Versão realista: a faixa azul central é a parte compartilhada.</em></td>
</tr>
</table>

```python
a & b  # {3, 4}
```

### 2.4 Diferença A − B

Retorna os elementos que estão em A, mas não em B. Pode ser escrita como `A.difference(B)` ou `A - B`.

<table>
<tr>
<td align="center"><img src="imagens/diferenca-a-menos-b-2d.jpeg" alt="Diagrama de Venn 2D com apenas a parte do conjunto A que não toca B preenchida em azul" width="20%"><br><em>Diagrama 2D de A − B: a parte de A que fica fora de B.</em></td>
<td align="center"><img src="imagens/diferenca-a-menos-b-realista.jpeg" alt="Duas bolas de pelúcia, a da esquerda com a metade azul, representando a parte de um conjunto que não é compartilhada com o outro" width="20%"><br><em>Versão realista de A − B: a parte azul é só de A.</em></td>
</tr>
</table>

```python
a - b  # {1, 2}
```

### 2.5 Diferença B − A

Retorna os elementos que estão em B, mas não em A. A ordem importa: `A - B` é diferente de `B - A`.

<img src="imagens/diferenca-b-menos-a-2d.jpeg" alt="Diagrama de Venn 2D com apenas a parte do conjunto B que não toca A preenchida em azul" width="20%">

*Diagrama 2D de B − A: a parte de B que fica fora de A.*

```python
b - a  # {5, 6}
```

### 2.6 Diferença simétrica

Retorna os elementos que estão em A ou em B, mas não em ambos. Equivale à união menos a interseção. Pode ser escrita como `A.symmetric_difference(B)` ou `A ^ B`.

<table>
<tr>
<td align="center"><img src="imagens/diferenca-simetrica-2d.jpeg" alt="Diagrama de Venn 2D com as partes exclusivas de A e de B em azul e a interseção em branco" width="20%"><br><em>Diagrama 2D: a interseção fica de fora.</em></td>
<td align="center"><img src="imagens/diferenca-simetrica-realista.jpeg" alt="Duas bolas de pelúcia azuis com uma faixa branca no meio, representando os elementos que não são compartilhados" width="20%"><br><em>Versão realista: a faixa branca central é a interseção, que fica de fora.</em></td>
</tr>
</table>

```python
a ^ b  # {1, 2, 5, 6}
```

### 2.7 Superconjunto e subconjunto

* `A.issuperset(B)` ou `A >= B` verifica se A contém todos os elementos de B.
* `A.issubset(B)` ou `A <= B` verifica o contrário: se A está contido em B.

Ambos retornam `True` ou `False`.

```python
a = {1, 2, 3, 4}
c = {1, 2}
a.issuperset(c)  # True
c.issubset(a)    # True
```

Este tipo de relação não tem uma ilustração neste guia, porque os diagramas de Venn com um conjunto inteiro preenchido não representam bem a inclusão.

### 2.8 Conjuntos disjuntos

`A.isdisjoint(B)` verifica se A e B não têm nenhum elemento em comum. Retorna `True` quando a interseção é vazia, e `False` quando existe pelo menos um elemento compartilhado.

<img src="imagens/disjuntos-realista.jpeg" alt="Duas bolas de pelúcia azuis encostadas, sem sobreposição, representando dois conjuntos sem elementos em comum" width="20%">

*Versão realista de conjuntos disjuntos: as duas partes se encostam, mas não se sobrepõem.*

```python
a.isdisjoint({9, 10})  # True
a.isdisjoint(b)        # False: há 3 e 4 em comum
```

## 3. Métodos de modificação e consulta

Os métodos abaixo alteram o conjunto no lugar, exceto `copy()`.

| Método | O que faz | Erro se não existir |
|---|---|---|
| `add(valor)` | Adiciona o valor, se ainda não existir | Não gera erro |
| `discard(valor)` | Remove o valor, se existir | Não gera erro |
| `remove(valor)` | Remove o valor | `KeyError` |
| `pop()` | Remove e devolve um elemento arbitrário | `KeyError` se estiver vazio |
| `copy()` | Cria uma cópia rasa independente | Não gera erro |
| `clear()` | Esvazia o conjunto | Não gera erro |

### 3.1 `add()` e `discard()`

`add()` ignora o valor se ele já estiver no conjunto, sem duplicar. `discard()` remove o valor se ele existir, e não faz nada caso contrário.

### 3.2 `remove()` versus `discard()`

A diferença está no valor ausente: `remove()` gera `KeyError`, e `discard()` não gera erro. Use `discard()` quando a ausência do item não for um problema.

### 3.3 `pop()`, `copy()` e `clear()`

* `pop()` remove e devolve um elemento, mas você não escolhe qual. Como o conjunto não tem ordem definida, não se deve supor qual item sairá.
* `copy()` cria uma cópia rasa e independente do conjunto.
* `clear()` esvazia o conjunto, deixando `set()`.

## 4. Uso em teste de software

Conjuntos comparam coleções sem depender da ordem. Alguns usos:

* **Permissões:** verificar se o conjunto de permissões retornado pela API contém todas as exigidas, com `issuperset()`.
* **Diferenças entre ambientes:** descobrir o que faltou ou sobrou entre dois ambientes ou dois snapshots, com `difference()` e `symmetric_difference()`.
* **Sobreposição de IDs:** validar que duas listas de IDs não se repetem, com `isdisjoint()`.

## 5. Código de exemplo

O código abaixo é o exemplo do material original, sem alterações.

```python
# =====================================================================
# 1. UNICIDADE E PEGADINHA DE STRING INTEIRA VS. CARACTERES
# =====================================================================
lista_com_duplicados = ["CT01", "CT02", "CT01", "CT03", "CT02"]
unicos = set(lista_com_duplicados)
print("Sem duplicados:", unicos)

print("set('abacaxi') -> caracteres:", set("abacaxi"))
print("set(['abacaxi']) -> string inteira:", set(["abacaxi"]))
print("set(('abacaxi',)) -> string inteira via tupla:", set(("abacaxi",)), "\n")


# =====================================================================
# 2. OPERAÇÕES ENTRE CONJUNTOS (A E B)
# =====================================================================
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print("União (a.union(b) | a | b):               ", a.union(b), "|", a | b)
print("Interseção (a.intersection(b) | a & b):     ", a.intersection(b), "|", a & b)
print("Diferença A - B (a.difference(b)):          ", a.difference(b))
print("Diferença B - A (b.difference(a)):          ", b.difference(a))
print("Dif. Simétrica (a.symmetric_difference(b)): ", a.symmetric_difference(b))

c = {1, 2}
print("a.issuperset(c) (A contém C?):              ", a.issuperset(c))
print("c.issubset(a) (C está contido em A?):       ", c.issubset(a))

d = {9, 10}
print("a.isdisjoint(d) (A e D sem itens em comum?):", a.isdisjoint(d))
print("a.isdisjoint(b) (A e B sem itens em comum?):", a.isdisjoint(b), "\n")


# =====================================================================
# 3. MÉTODOS: add, discard, remove, pop, copy, clear
# =====================================================================
tags = {"smoke", "regressao"}
tags.add("api")
tags.add("smoke")  # ignorado por já existir
print("Após add:", tags)

tags.discard("inexistente")  # sem erro
print("Após discard('inexistente'):", tags)

try:
    tags.remove("inexistente")  # gera KeyError
except KeyError as erro:
    print(f"remove('inexistente') falhou como esperado -> KeyError: {erro}")

removido = tags.pop()  # remove e retorna algum elemento
print(f"pop() removeu '{removido}' -> restante:", tags)

copia_tags = tags.copy()
tags.clear()
print("Após clear():", tags, "| cópia intacta:", copia_tags)
```

## 6. Resumo

| Operação | Sintaxe | Resultado com A = {1, 2, 3, 4} e B = {3, 4, 5, 6} |
|---|---|---|
| União | `A \| B` | `{1, 2, 3, 4, 5, 6}` |
| Interseção | `A & B` | `{3, 4}` |
| Diferença A − B | `A - B` | `{1, 2}` |
| Diferença B − A | `B - A` | `{5, 6}` |
| Diferença simétrica | `A ^ B` | `{1, 2, 5, 6}` |
| Superconjunto | `A >= B` | Depende dos elementos |
| Disjuntos | `A.isdisjoint(B)` | `False` (há 3 e 4 em comum) |
| Adicionar | `A.add(valor)` | Acrescenta sem duplicar |
| Remover sem erro | `A.discard(valor)` | Remove se existir |
| Remover com erro | `A.remove(valor)` | `KeyError` se não existir |