# Tuplas em Python

Este guia explica o que define uma tupla (`tuple`), como criá-la, quais operações ela compartilha com as listas e por que a imutabilidade é útil em testes de software. O código executável está no próprio README, na seção 4.

## Sumário

1. [O que define uma tupla](#1-o-que-define-uma-tupla)
   - [Imutabilidade](#11-imutabilidade)
   - [Pegadinha: objetos mutáveis dentro da tupla](#12-pegadinha-objetos-mutáveis-dentro-da-tupla)
   - [Formas de criar](#13-formas-de-criar)
   - [Tupla de um único elemento](#14-tupla-de-um-único-elemento)
2. [Operações que funcionam como nas listas](#2-operações-que-funcionam-como-nas-listas)
3. [Por que tuplas importam em teste de software](#3-por-que-tuplas-importam-em-teste-de-software)
   - [Exemplo cotidiano](#31-exemplo-cotidiano)
4. [Código executável](#4-código-executável)
5. [Resumo](#5-resumo)

## 1. O que define uma tupla

Uma tupla é uma sequência ordenada, como a lista, mas **imutável**: depois de criada, sua estrutura não pode ser alterada.

### 1.1 Imutabilidade

Tentar alterar um item diretamente gera `TypeError`:

```python
frutas = ("laranja", "uva", "pera")
frutas[0] = "morango"  # TypeError: 'tuple' object does not support item assignment
```

Os métodos que alteram listas, como `.append()`, `.pop()`, `.sort()` e `.clear()`, não existem em tuplas. Chamá-los gera `AttributeError`, e não `TypeError`:

```python
frutas.append("morango")  # AttributeError: 'tuple' object has no attribute 'append'
```

### 1.2 Pegadinha: objetos mutáveis dentro da tupla

A tupla em si é imutável, mas, se ela contiver uma lista, o conteúdo dessa lista ainda pode ser alterado, porque a tupla guarda apenas a referência para ela:

```python
dados = ([1, 2], "fixo")
dados[0].append(3)  # funciona: a lista interna mudou
print(dados)        # ([1, 2, 3], 'fixo')
```

Para que a tupla seja realmente imutável, todos os itens devem ser imutáveis também.

### 1.3 Formas de criar

Há três formas de criar uma tupla:

* **Valores entre parênteses, separados por vírgula:** `("laranja", "uva", "pera",)`. A vírgula final é permitida e comum.
* **Construtor `tuple(iteravel)`:** converte qualquer iterável.

```python
tuple("python")        # ('p', 'y', 't', 'h', 'o', 'n')
tuple([1, 2, 3, 4])    # (1, 2, 3, 4)
```

### 1.4 Tupla de um único elemento

Com um único valor, a vírgula é obrigatória. Sem ela, os parênteses são apenas agrupamento, e o resultado é o próprio valor:

```python
pais = ("Brasil",)   # tupla de um elemento
nao_e_tupla = ("Brasil")  # str, pois não há vírgula
```

## 2. Operações que funcionam como nas listas

As operações que não alteram a estrutura funcionam de forma semelhante à lista:

| Operação | Exemplo | Resultado |
|---|---|---|
| Índice positivo e negativo | `frutas[0]`, `frutas[-1]` | `'laranja'`, `'pera'` |
| Fatiamento | `frutas[::-1]` | `('pera', 'uva', 'laranja')` |
| Percorrer com `for` | `for item in frutas:` | Um item por vez |
| Pertencimento | `"uva" in frutas` | `True` |
| Tamanho | `len(frutas)` | `3` |
| Contar | `numeros.count(2)` | Quantidade de ocorrências |
| Posição | `numeros.index(3)` | Índice da primeira ocorrência |
| Ordenar | `sorted((9, 2, 5))` | `[2, 5, 9]` (retorna uma lista) |

`sorted()` não altera a tupla. Ele devolve uma nova lista ordenada.

## 3. Por que tuplas importam em teste de software

* **Dados constantes:** tuplas guardam conjuntos fixos de status, códigos esperados, coordenadas ou parâmetros de cenário que não devem ser modificados durante os testes.
* **Chaves de dicionário e elementos de `set`:** listas são mutáveis, então não podem ser chaves de `dict` nem elementos de `set`. Tuplas com elementos imutáveis podem.
* **Desempacotamento:** permite ler pares como `(entrada, esperado)` de forma limpa, dentro de um `for`.

### 3.1 Exemplo cotidiano

Pense em uma etiqueta de identificação de uma caixa de ferramentas, impressa com o nome e o número de série. Ela não deve ser alterada depois de impressa, senão a informação deixa de ser confiável. Uma tupla funciona assim: os dados ficam fixos, e qualquer tentativa de trocar um deles é recusada.

## 4. Código executável

O código abaixo pode ser copiado e executado no terminal ou no REPL. Ele cobre criação, operações não mutantes, imutabilidade e validação de casos de teste com desempacotamento.

```python
# =====================================================================
# 1. CRIAÇÃO DE TUPLAS (INCLUINDO TUPLA DE 1 ELEMENTO)
# =====================================================================
frutas = ("laranja", "uva", "pera",)
letras = tuple("python")
numeros = tuple([1, 2, 3, 4])
pais = ("Brasil",)
nao_e_tupla = ("Brasil")  # str, pois não tem vírgula

print("frutas:", frutas, "| tipo:", type(frutas).__name__)
print("letras:", letras)
print("numeros:", numeros)
print("pais:", pais, "| tipo:", type(pais).__name__)
print("nao_e_tupla:", nao_e_tupla, "| tipo:", type(nao_e_tupla).__name__, "\n")


# =====================================================================
# 2. OPERAÇÕES NÃO MUTANTES: ÍNDICE, FATIAMENTO, len(), count(), index(), sorted()
# =====================================================================
print("frutas[0]:", frutas[0], "| frutas[-1]:", frutas[-1])
print("frutas[::-1]:", frutas[::-1])
print("len(numeros):", len(numeros))
print("numeros.count(2):", numeros.count(2))
print("numeros.index(3):", numeros.index(3))
print("sorted((9, 2, 5)):", sorted((9, 2, 5)), "\n")


# =====================================================================
# 3. IMUTABILIDADE NA PRÁTICA E DESEMPACOTAMENTO EM CENÁRIOS DE TESTE
# =====================================================================
try:
    frutas[0] = "morango"
except TypeError as erro:
    print(f"Alterar tupla falhou como esperado -> TypeError: {erro}")

# Usando tuplas de (entrada, esperado) para validar casos de teste:
casos_paridade = (
    (2, True),
    (7, False),
    (0, True),
)

for valor, esperado_par in casos_paridade:
    obtido_par = (valor % 2 == 0)
    assert obtido_par == esperado_par, f"Falhou para {valor}: esperado {esperado_par}, obtido {obtido_par}"
    print(f"[OK] valor={valor} -> par={obtido_par}")
```

Saída esperada do bloco:

```text
frutas: ('laranja', 'uva', 'pera') | tipo: tuple
letras: ('p', 'y', 't', 'h', 'o', 'n')
numeros: (1, 2, 3, 4)
pais: ('Brasil',) | tipo: tuple
nao_e_tupla: Brasil | tipo: str 

frutas[0]: laranja | frutas[-1]: pera
frutas[::-1]: ('pera', 'uva', 'laranja')
len(numeros): 4
numeros.count(2): 1
numeros.index(3): 2
sorted((9, 2, 5)): [2, 5, 9] 

Alterar tupla falhou como esperado -> TypeError: 'tuple' object does not support item assignment
[OK] valor=2 -> par=True
[OK] valor=7 -> par=False
[OK] valor=0 -> par=True
```

## 5. Resumo

| Conceito | Regra | Exemplo |
|---|---|---|
| Criação | Parênteses e vírgulas | `("a", "b")` |
| Tupla de um elemento | Vírgula obrigatória | `("Brasil",)` |
| Conversão | `tuple(iteravel)` | `tuple("ab")` → `('a', 'b')` |
| Alteração de item | `TypeError` | `t[0] = 1` |
| Método de lista | `AttributeError` | `t.append(1)` |
| Mutável dentro da tupla | Conteúdo pode mudar | `([1], 'x')[0].append(2)` |
| Chave de `dict` | Permitida se os itens forem imutáveis | `{(1, 2): 'ok'}` |