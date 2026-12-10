# Manipulação de Strings em Python

Este guia explica os métodos que transformam, limpam, alinham e juntam textos em Python: `upper()`, `lower()`, `title()`, `strip()`, `lstrip()`, `rstrip()`, `center()` e `join()`. Cada método é mostrado com um exemplo do dia a dia e com um uso prático em testes de software.

## Sumário

1. [Transformação de caixa: `upper()`, `lower()` e `title()`](#1-transformação-de-caixa-upper-lower-e-title)
   - [Exemplo cotidiano](#11-exemplo-cotidiano)
   - [Pegadinha do `title()`](#12-pegadinha-do-title)
2. [Remoção de espaços: `strip()`, `lstrip()` e `rstrip()`](#2-remoção-de-espaços-strip-lstrip-e-rstrip)
   - [Exemplo cotidiano](#21-exemplo-cotidiano)
   - [Uso em testes](#22-uso-em-testes)
3. [Centralização: `center()`](#3-centralização-center)
4. [Junção com separador: `join()`](#4-junção-com-separador-join)
   - [Sintaxe invertida](#41-sintaxe-invertida)
   - [Usos práticos em testes](#42-usos-práticos-em-testes)
   - [Atenção: `join()` aceita apenas `str`](#43-atenção-join-aceita-apenas-str)
5. [Tabela dos métodos](#5-tabela-dos-métodos)
6. [Exemplos práticos de código](#6-exemplos-práticos-de-código)
7. [Resumo](#7-resumo)

## 1. Transformação de caixa: `upper()`, `lower()` e `title()`

| Método | O que faz | Entrada | Saída |
|---|---|---|---|
| `upper()` | Converte todos os caracteres para maiúsculo | `"worlDskILls"` | `"WORLDSKILLS"` |
| `lower()` | Converte todos os caracteres para minúsculo | `"worlDskILls"` | `"worldskills"` |
| `title()` | Coloca a primeira letra de cada palavra em maiúsculo e o restante em minúsculo | `"worlDskILls"` | `"Worldskills"` |

### 1.1 Exemplo cotidiano

Pense em um formulário de cadastro. O sistema recebe o nome digitado de qualquer jeito, como `"ANA silva"`, e padroniza para `"Ana Silva"` antes de salvar. Essa padronização é feita com `title()`.

### 1.2 Pegadinha do `title()`

O `title()` considera uma palavra como qualquer sequência de letras sem espaços. Por isso, `"worlDskILls"` é uma única palavra, e o resultado é `"Worldskills"`, com o `s` final em minúsculo.

Além disso, apóstrofos, números e símbolos podem produzir resultados inesperados. Por exemplo, `"don't".title()` resulta em `"Don'T"`, porque o `t` depois do apóstrofo também vira maiúsculo. Em testes, vale verificar o `title()` com entradas variadas antes de usá-lo para formatar nomes ou títulos.

## 2. Remoção de espaços: `strip()`, `lstrip()` e `rstrip()`

Esses métodos removem caracteres de espaço em branco das extremidades da string. Entre eles estão o espaço (`' '`), a tabulação (`'\t'`) e a quebra de linha (`'\n'`). Os espaços no meio do texto não são afetados.

| Método | Remove de onde |
|---|---|
| `strip()` | Início e fim |
| `lstrip()` | Apenas o início (left) |
| `rstrip()` | Apenas o fim (right) |

### 2.1 Exemplo cotidiano

Ao digitar o login em um site, é comum deixar um espaço sem querer no fim, como `"admin "`. Para o sistema, `"admin "` e `"admin"` são textos diferentes. Remover os espaços das extremidades antes de comparar evita que um usuário correto seja recusado.

### 2.2 Uso em testes

Usuários e formulários costumam enviar valores como `" admin "` ou `"123\n"`. Sem limpeza, a comparação falha:

```python
"admin " == "admin"                # False
"admin ".strip() == "admin"        # True
```

Por isso, é comum aplicar `strip()` nas entradas antes de validar ou comparar os dados.

## 3. Centralização: `center()`

O método `center(largura, caractere)` alinha a string no centro de uma largura total. O segundo argumento é opcional: se não for informado, o preenchimento é feito com espaços.

No exemplo, `"worldskills"` tem 11 caracteres. Em uma largura de 20, sobram 9 posições para preencher, e o resultado é `"----worldskills-----"`, com 4 traços à esquerda e 5 à direita.

**Uso prático:** cabeçalhos visuais em logs, relatórios de teste e saídas no terminal, como:

```python
print("worldskills".center(20, "-"))
```

## 4. Junção com separador: `join()`

### 4.1 Sintaxe invertida

Diferente dos outros métodos, o `join()` é chamado a partir do separador, e o iterável é passado como argumento:

```python
'.'.join("worldskills")  # 'w.o.r.l.d.s.k.i.l.l.s'
```

O separador é colocado entre cada elemento, mas não depois do último.

### 4.2 Usos práticos em testes

O `join()` é útil para montar textos a partir de listas:

| Uso | Código | Resultado |
|---|---|---|
| Identificador de evidência de teste | `"-".join(["CT01", "LOGIN", "SUCESSO"])` | `"CT01-LOGIN-SUCESSO"` |
| Mensagem de log com várias falhas | `", ".join(erros_encontrados)` | `"Falha no campo e-mail, Timeout na API"` |
| Linha de saída estruturada | `";".join(["CT01", "Passou", "12ms"])` | `"CT01;Passou;12ms"` |

Para as falhas em uma única mensagem, `join()` é mais limpo e mais rápido do que concatenar com `+=` dentro de um `for`.

### 4.3 Atenção: `join()` aceita apenas `str`

Todos os itens do iterável devem ser strings. Uma lista de números gera `TypeError`:

```python
numeros = [10, 20, 30]
", ".join(numeros)                      # TypeError
", ".join(str(x) for x in numeros)      # "10, 20, 30"
```

## 5. Tabela dos métodos

| Método | Entrada | Saída |
|---|---|---|
| `"worlDskILls".upper()` | `"worlDskILls"` | `"WORLDSKILLS"` |
| `"worlDskILls".lower()` | `"worlDskILls"` | `"worldskills"` |
| `"worlDskILls".title()` | `"worlDskILls"` | `"Worldskills"` |
| `"     worldskills      ".strip()` | `"     worldskills      "` | `"worldskills"` |
| `"     worldskills      ".lstrip()` | `"     worldskills      "` | `"worldskills      "` |
| `"     worldskills      ".rstrip()` | `"     worldskills      "` | `"     worldskills"` |
| `"worldskills".center(20, "-")` | `"worldskills"` | `"----worldskills-----"` |
| `'.'.join("worldskills")` | `"worldskills"` | `"w.o.r.l.d.s.k.i.l.l.s"` |

## 6. Exemplos práticos de código

O código abaixo reúne os exemplos das seções 1 a 4.

```python
proposito = "worlDskILls"
print(f"Texto original: {proposito}")
print (proposito.upper())

#Tudo minusculo
proposito = "worlDskILls"
print(proposito.lower())

#Titulo com primeira letra maiscula
proposito = "worlDskILls"
print(proposito.title())

#Eliminando espaços em branco
proposito = "     worldskills      "
print(f"Texto original: {proposito}")
print(proposito.strip())
print(proposito.lstrip())
print(proposito.rstrip())

#Junções e centralizações
proposito = "worldskills"
print(f"Texto original: {proposito}")
print(proposito.center(20, "-")) #Segundo elemento opcional, se não, virá espaço em branco

print('.'.join(proposito)) #Passa letra a letra e nesse caso ele esta adicionando um ponto entre cada letra, ele pode ser utilizado no seu software para....
```

## 7. Resumo

| Método | Função | Uso típico |
|---|---|---|
| `upper()` | Tudo em maiúsculo | Comparar códigos sem diferenciar caixa |
| `lower()` | Tudo em minúsculo | Padronizar e-mails e logins |
| `title()` | Primeira letra de cada palavra em maiúsculo | Formatar nomes |
| `strip()` | Remove espaços das duas pontas | Limpar entradas de formulário |
| `lstrip()` | Remove espaços do início | Limpar textos com recuo à esquerda |
| `rstrip()` | Remove espaços do fim | Limpar quebras de linha no fim |
| `center(largura, caractere)` | Centraliza com preenchimento | Cabeçalhos de logs e relatórios |
| `separador.join(iterável)` | Junta itens com separador | Identificadores, mensagens e linhas de saída |