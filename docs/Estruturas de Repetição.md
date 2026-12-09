# Laços de Repetição em Python: `for` e `while`

Este guia explica os laços de repetição do Python, `for` e `while`, o uso de `range()`, os controles de fluxo `break` e `continue`, e outras formas do `for` que aparecem com frequência. O exemplo é um conjunto de testes simples sobre texto e um menu de caixa eletrônico.

## Sumário

1. [Visão geral](#1-visão-geral)
2. [`for` sobre iterável](#2-for-sobre-iterável)
   - [Exemplo cotidiano](#21-exemplo-cotidiano)
   - [Normalização de maiúsculas e minúsculas](#22-normalização-de-maiúsculas-e-minúsculas)
   - [Caracteres que não são letras](#23-caracteres-que-não-são-letras)
3. [`for` com `range()`](#3-for-com-range)
4. [`while` com condição de parada](#4-while-com-condição-de-parada)
   - [Exemplo cotidiano](#41-exemplo-cotidiano)
   - [Pontos de atenção em testes](#42-pontos-de-atenção-em-testes)
5. [`break` e `continue`](#5-break-e-continue)
6. [Outras formas úteis do `for`](#6-outras-formas-úteis-do-for)
   - [`enumerate()`](#61-enumerate)
   - [Dicionários com `.items()`](#62-dicionários-com-items)
   - [`else` em laços](#63-else-em-laços)
7. [Alternativa ao `switch/case`: `match/case`](#7-alternativa-ao-switchcase-matchcase)
8. [Exemplo de código](#8-exemplo-de-código)
   - [Ajustes de indentação e de fluxo](#81-ajustes-de-indentação-e-de-fluxo)
9. [Resumo](#9-resumo)

## 1. Visão geral

O Python tem dois laços de repetição nativos:

| Laço | Quando usar | Exemplo |
|---|---|---|
| `for` | Quando você sabe o que vai percorrer, como um texto, uma lista ou uma sequência de números | `for letra in texto:` |
| `while` | Quando a repetição depende de uma condição, como uma opção de menu | `while opcao != 0:` |

O Python não tem `do...while` nativo, como em C ou Java. Para simular a execução pelo menos uma vez, usa-se um `while` com uma variável inicial que deixa a condição verdadeira, como `opcao = -1` nos exemplos deste guia.

## 2. `for` sobre iterável

Um iterável é um objeto que pode ser percorrido elemento por elemento. Uma `str` é um iterável, e a cada volta do laço a variável recebe um caractere.

```python
for letra in texto:
    print(letra)
```

### 2.1 Exemplo cotidiano

Pense em ler um livro página por página. Você sabe que vai passar por todas as páginas, na ordem, e para quando chega ao fim. O `for` faz exatamente isso com os caracteres de um texto.

### 2.2 Normalização de maiúsculas e minúsculas

Se as vogais estão escritas em maiúsculo, como em `Vogais = "AEIOU"`, a comparação `letra in Vogais` ignora as vogais minúsculas. Por isso, o texto deve ser normalizado antes, com `letra.upper()`.

### 2.3 Caracteres que não são letras

Um espaço, um número ou um sinal de pontuação também são caracteres. Sem tratamento, eles caem no `else` e são classificados como "não é uma vogal". Em testes mais refinados, o teste `letra.isalpha()` separa letras de outros caracteres.

## 3. `for` com `range()`

A função `range(início, fim, passo)` gera uma sequência de números. O início é incluído, o fim é excluído, e o passo define o avanço.

| Chamada | Valores gerados |
|---|---|
| `range(5)` | `0, 1, 2, 3, 4` |
| `range(2, 6)` | `2, 3, 4, 5` |
| `range(0, 51, 5)` | `0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50` |

O limite superior nunca é gerado. Por isso, `range(0, 51, 5)` termina em `50`, e não em `51`.

Com `print(numero, end="")`, os valores ficam colados (`05101520...`). Para separá-los com espaço, use `end=" "`.

## 4. `while` com condição de parada

O `while` repete o bloco enquanto a condição for verdadeira. A condição é reavaliada a cada volta.

```python
opcao = -1
while opcao != 0:
    opcao = int(input("[1] Sacar [2] Extrato [0] Sair: "))
```

A variável `opcao` começa com `-1`, que é diferente de `0`, para garantir que o laço rode pelo menos uma vez.

### 4.1 Exemplo cotidiano

Pense no menu de um caixa eletrônico. Ele mostra as opções, executa a escolha e volta a mostrar o menu, até que você escolha sair. O `while` representa essa repetição: o menu reaparece enquanto a opção de sair não for escolhida.

### 4.2 Pontos de atenção em testes

1. **Opção inválida:** se o usuário digita `3` ou `99`, nenhuma condição é atendida, e o menu reaparece sem aviso. Um `else` com uma mensagem de opção inválida evita essa falha silenciosa.
2. **Texto no lugar de número:** se o usuário digita `"abc"`, `int()` gera `ValueError`. Esse erro deve ser tratado com `try` e `except`.

## 5. `break` e `continue`

| Comando | Efeito |
|---|---|
| `break` | Encerra o laço imediatamente e continua o programa depois dele |
| `continue` | Pula o restante da iteração atual e volta ao início do laço, reavaliando a condição |

```python
while True:
    opcao = int(input("Informe um número: "))
    if opcao == 1:
        break       # sai do laço
    elif opcao == 2:
        continue    # volta ao início do laço
```

**Código inalcançável:** qualquer instrução colocada logo depois de um `break` no mesmo bloco nunca é executada, porque o `break` já encerrou o laço. Uma mensagem de saída deve ficar antes do `break`.

## 6. Outras formas úteis do `for`

Além de percorrer textos e sequências numéricas, o `for` tem recursos que aparecem em muitos códigos reais.

### 6.1 `enumerate()`

Quando você precisa do índice e do valor ao mesmo tempo, use `enumerate()`:

```python
for indice, letra in enumerate("SENAI"):
    print(indice, letra)  # 0 S, 1 E, 2 N, 3 A, 4 I
```

### 6.2 Dicionários com `.items()`

Para percorrer chaves e valores de um dicionário ao mesmo tempo:

```python
notas = {"CT01": 9.5, "CT02": 7.0}
for caso, nota in notas.items():
    print(f"{caso}: {nota}")
```

### 6.3 `else` em laços

O bloco `else` de um laço é executado somente quando o laço termina naturalmente, ou seja, sem ter sido interrompido por `break`. É útil para procurar algo: se o `break` não acontecer, o item não foi encontrado.

```python
for caso in ["CT01", "CT02", "CT03"]:
    if caso == "CT05":
        print("Caso encontrado")
        break
else:
    print("CT05 não está na lista")
```

## 7. Alternativa ao `switch/case`: `match/case`

Python não tem `switch/case` como outras linguagens. A forma equivalente, a partir do Python 3.10, é o `match/case`:

```python
opcao = int(input("[1] Sacar [2] Extrato [0] Sair: "))

match opcao:
    case 1:
        print("Sacando...")
    case 2:
        print("Exibindo o extrato...")
    case 0:
        print("Saindo...")
    case _:
        print("Opção inválida")
```

O `case _` funciona como um `else`: ele captura qualquer valor que não tenha sido tratado pelos casos anteriores.

## 8. Exemplo de código

O código abaixo reúne os exemplos das seções 2, 3, 4 e 5. Ele pede um texto e um número no terminal.

```python
texto = input("Digite um texto: ")
Vogais = "AEIOU"

#interavel
for letra in texto:
    if letra.upper() in Vogais:
        print(f"{letra} é uma vogal")
    else:
        print(f"{letra} não é uma vogal")


    #range
        for numero in range(0, 51, 5):
            print(numero, end= "")


    #while
    opcao = -1

while opcao != 0:
    opcao = int(input("[1] Sacar \n[2] Extrato \n[0] Sair \n: "))

    if opcao == 1:
        print("Sacando...")

    elif opcao == 2:
        print("Exibindo o extrato...")

#switch case


opcao = -1

while opcao != 0:
    opcao = int(input("Informe um número: "))
    if(opcao == 1):
        break
        print("Saindo do loop...")
    elif(opcao == 2):
        continue
```

### 8.1 Ajustes de indentação e de fluxo

Há três problemas de indentação e fluxo no código acima:

1. **`range` dentro do `else`:** o `for numero in range(...)` está indentado no nível do bloco `else` do `for letra`. Por isso, o laço de `range` roda uma vez para cada caractere que não é vogal, e não uma única vez.
2. **`opcao = -1` dentro do `for`:** essa linha está no corpo do `for letra`, e não antes do `while`. Ela é executada a cada caractere, e não serve para o `while`.
3. **`print` depois do `break`:** a mensagem `"Saindo do loop..."` nunca é exibida, porque o `break` encerra o laço antes dela.

A versão abaixo corrige somente a indentação e a ordem dessas instruções. O restante do código foi mantido:

```python
texto = input("Digite um texto: ")
Vogais = "AEIOU"

# iterável
for letra in texto:
    if letra.upper() in Vogais:
        print(f"{letra} é uma vogal")
    else:
        print(f"{letra} não é uma vogal")

# range
for numero in range(0, 51, 5):
    print(numero, end=" ")

# while
opcao = -1
while opcao != 0:
    opcao = int(input("[1] Sacar \n[2] Extrato \n[0] Sair \n: "))

    if opcao == 1:
        print("Sacando...")

    elif opcao == 2:
        print("Exibindo o extrato...")

# switch case (while com break e continue)
opcao = -1
while opcao != 0:
    opcao = int(input("Informe um número: "))
    if(opcao == 1):
        print("Saindo do loop...")
        break
    elif(opcao == 2):
        continue
```

Na versão corrigida, `end=" "` foi usado para separar os números do `range`, como sugerido na seção 3.

## 9. Resumo

| Recurso | Para que serve | Exemplo |
|---|---|---|
| `for` sobre iterável | Percorrer caracteres, listas e outros iteráveis | `for letra in texto:` |
| `range(início, fim, passo)` | Gerar uma sequência numérica, sem o fim | `range(0, 51, 5)` |
| `while` | Repetir enquanto a condição for verdadeira | `while opcao != 0:` |
| `break` | Encerrar o laço imediatamente | `break` |
| `continue` | Pular para a próxima volta | `continue` |
| `enumerate()` | Índice e valor juntos | `for i, x in enumerate(lista):` |
| `.items()` | Chave e valor de um dicionário | `for k, v in d.items():` |
| `for ... else` | Executar algo só se não houve `break` | `else:` após o laço |
| `match/case` | Alternativa ao `switch/case` (Python 3.10+) | `case 1:` |