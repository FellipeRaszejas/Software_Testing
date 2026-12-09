# Fatiamento de Strings em Python

Este guia explica o fatiamento de sequências em Python, com a sintaxe `sequencia[inicio:fim:passo]`. Ele mostra como extrair partes de uma string, como inverter um texto e por que o limite final é o ponto de erro mais comum.

## Sumário

1. [Sintaxe do fatiamento](#1-sintaxe-do-fatiamento)
   - [Exemplo cotidiano](#11-exemplo-cotidiano)
2. [Índices de uma string](#2-índices-de-uma-string)
3. [Exemplos de fatiamento](#3-exemplos-de-fatiamento)
   - [Acesso a um caractere](#31-acesso-a-um-caractere)
   - [Do início até um índice](#32-do-início-até-um-índice)
   - [De um índice até o final](#33-de-um-índice-até-o-final)
   - [Intervalo entre dois índices](#34-intervalo-entre-dois-índices)
   - [Cópia completa](#35-cópia-completa)
4. [Inverter a string com `[::-1]`](#4-inverter-a-string-com--1)
5. [Uso em testes de software](#5-uso-em-testes-de-software)
6. [Exemplos práticos de código](#6-exemplos-práticos-de-código)
7. [Resumo](#7-resumo)

## 1. Sintaxe do fatiamento

```python
sequencia[inicio:fim:passo]
```

| Parte | Significado | Padrão |
|---|---|---|
| `inicio` | Índice onde começa, incluindo esse caractere | Início da sequência (`0` para passo positivo) |
| `fim` | Índice onde termina, sem incluir esse caractere | Final da sequência |
| `passo` | Quanto avançar a cada caractere, e em que direção | `1` |

O `fim` é exclusivo: o fatiamento para antes dele. Por isso, `nome[0:3]` pega os índices `0`, `1` e `2`, e não o `3`.

### 1.1 Exemplo cotidiano

Pense em um bolo cortado em fatias numeradas. Ao pedir "da fatia 2 até a 5", você recebe as fatias 2, 3 e 4. A última, a 5, fica de fora. Um fatiamento de string funciona da mesma forma, com caracteres no lugar das fatias.

## 2. Índices de uma string

Cada caractere tem uma posição, começando em `0`. Espaços também contam como caracteres. Para a string `nome = "Fellipe Oliveira Raszejas"`, a numeração é:

| Índice | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | ... |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Caractere | F | e | l | l | i | p | e | ` ` | O | l | i | v | e | i | r | a | ` ` | R | ... |

A string tem 25 caracteres, de `0` a `24`.

## 3. Exemplos de fatiamento

Os exemplos a seguir usam `nome = "Fellipe Oliveira Raszejas"`.

### 3.1 Acesso a um caractere

```python
nome[0]  # 'F'
```

Usar um único índice é indexação, e não fatiamento. O resultado é um caractere, com comprimento `1`.

### 3.2 Do início até um índice

```python
nome[:9]  # 'Fellipe O'
```

O início é omitido, então o fatiamento começa em `0`. O índice `9` não entra no resultado.

### 3.3 De um índice até o final

```python
nome[10:]  # 'liveira Raszejas'
```

O índice `10` é o `i` de "Oliveira". Como o fim foi omitido, o fatiamento vai até o último caractere.

### 3.4 Intervalo entre dois índices

```python
nome[10:16]  # 'liveir'
```

São pegos os índices `10` a `15`. O `a` de "Oliveira" está no índice `15`, então ele entra, mas o espaço no índice `16` fica de fora.

Para pegar a palavra "Oliveira" inteira, o intervalo é `nome[8:16]`, porque o `O` está no índice `8`.

**Regra prática:** para pegar `N` caracteres a partir do índice `i`, use `i : i + N`. Por exemplo, para pegar 6 caracteres a partir do `10`, o fim é `16`.

### 3.5 Cópia completa

```python
nome[:]  # 'Fellipe Oliveira Raszejas'
```

Omitindo início e fim, o fatiamento percorre a string inteira e devolve uma nova string idêntica à original.

## 4. Inverter a string com `[::-1]`

Quando o passo é `-1`, o Python anda de trás para frente, um caractere por vez. Como o sentido mudou, os valores padrão também mudam:

* sem `inicio`, o fatiamento começa pelo último caractere;
* sem `fim`, o fatiamento vai até o primeiro caractere, incluindo-o.

Com isso, o resultado é a string na ordem inversa:

```python
nome[::-1]  # 'sajezsaR arievilO epilleF'
```

O `O` de "Oliveira" é o último caractere de "arievilO", e não um `F`.

## 5. Uso em testes de software

* **Limite final:** o erro mais comum em fatiamento é esquecer que o `fim` é exclusivo. Se o teste espera 6 caracteres a partir do índice `10`, o fim correto é `16`, e não `15`.
* **Verificação de palíndromo:** `texto == texto[::-1]` é `True` quando o texto se lê igual nos dois sentidos, como em `"radar"`.
* **Testes de partes específicas:** fatiar permite conferir só o prefixo, o código ou o sufixo de uma resposta, sem comparar o texto inteiro.
* **Imutabilidade:** nenhum fatiamento altera a string original. Todos devolvem uma nova `str`, e a variável `nome` continua igual.

## 6. Exemplos práticos de código

O código abaixo pode ser executado no terminal ou no REPL. Ele mostra cada fatiamento das seções 3 e 4, e um exemplo de palíndromo.

```python
nome = "Fellipe Oliveira Raszejas"

print(f"Original ({len(nome)} chars): {nome!r}")
print(f"nome[0]      -> {nome[0]!r}")
print(f"nome[:9]     -> {nome[:9]!r}")
print(f"nome[10:]    -> {nome[10:]!r}")
print(f"nome[10:16]  -> {nome[10:16]!r}")
print(f"nome[:]      -> {nome[:]!r}")
print(f"nome[::-1]   -> {nome[::-1]!r}")

# Comparando com a palavra 'Oliveira' completa (índices 8 até 16):
print(f"nome[8:16]   -> {nome[8:16]!r}")

# Exemplo prático de teste com fatiamento e reversão:
palavra = "radar"
eh_palindromo = palavra == palavra[::-1]
print(f"'{palavra}' invertido é '{palavra[::-1]}' -> palíndromo? {eh_palindromo}")
```

A versão abaixo tem os mesmos fatiamentes, com um comentário em cada um, como no seu material original:

```python
nome = "Fellipe Oliveira Raszejas"

# Pega a letra nessa posição
nome[0]

# Pega as letras até essa posição (sem incluir o índice 9)
nome[:9]

# Pega as letras a partir dessa posição
nome[10:]

# Pega as letras dentre essas posições
nome[10:16]

# Pega tudo
nome[:]

# Inverte a string (o passo -1 percorre do fim para o início)
nome[::-1]
```

## 7. Resumo

| Expressão | Resultado | O que faz |
|---|---|---|
| `nome[0]` | `'F'` | Acessa um caractere pelo índice |
| `nome[:9]` | `'Fellipe O'` | Do início até o índice 8 |
| `nome[10:]` | `'liveira Raszejas'` | Do índice 10 até o final |
| `nome[10:16]` | `'liveir'` | Do índice 10 até o 15 |
| `nome[8:16]` | `'Oliveira'` | A palavra "Oliveira" completa |
| `nome[:]` | `'Fellipe Oliveira Raszejas'` | Cópia completa |
| `nome[::-1]` | `'sajezsaR arievilO epilleF'` | Inverte a string |