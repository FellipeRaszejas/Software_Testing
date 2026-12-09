# Estrutura Condicional em Python: `if`, `elif` e `else`

Este guia explica como o Python escolhe qual bloco de código executar com `if`, `elif` e `else`, como aninhar condicionais e como usar a expressão condicional em uma linha. O exemplo é um sistema de saque, usado para mostrar os casos de teste de cada caminho.

## Sumário

1. [`if`, `elif` e `else`](#1-if-elif-e-else)
   - [Exemplo cotidiano](#11-exemplo-cotidiano)
   - [Ponto de atenção em teste de software](#12-ponto-de-atenção-em-teste-de-software)
2. [Condicional aninhada (`if` dentro de `if`)](#2-condicional-aninhada-if-dentro-de-if)
3. [Expressão condicional em uma linha](#3-expressão-condicional-em-uma-linha)
4. [Indentação e formatação](#4-indentação-e-formatação)
5. [Exemplos práticos de código](#5-exemplos-práticos-de-código)
6. [Casos de teste](#6-casos-de-teste)
7. [Resumo](#7-resumo)

## 1. `if`, `elif` e `else`

O Python avalia as condições de cima para baixo e executa apenas o primeiro bloco cuja condição é verdadeira. Os demais são ignorados.

| Parte | Quando é avaliada | Função |
|---|---|---|
| `if` | Sempre, primeiro | Caminho principal, com a condição mais específica |
| `elif` | Só se o `if` anterior for `False` | Caso alternativo com outra condição |
| `else` | Só se nenhuma condição anterior for `True` | Caminho padrão |

No sistema de saque, o `if` verifica dois critérios ao mesmo tempo, com `and` (ambos precisam ser verdadeiros):

```python
if (saldo >= saque and saque > 0):
```

* `saldo >= saque`: há saldo suficiente.
* `saque > 0`: o valor é positivo.

Se os dois forem verdadeiros, o bloco do `if` é executado, e o `elif` e o `else` são ignorados.

O `elif` trata o caso de saque igual a zero, que não é válido, mas também não é falta de saldo:

```python
elif (saque == 0):
```

O `else` é o caminho padrão para qualquer outra situação.

### 1.1 Exemplo cotidiano

Pense em um caixa eletrônico que segue uma sequência de perguntas. Primeiro, verifica se o valor pedido é possível. Se não for, verifica se o valor é zero, para dar uma mensagem específica. Caso contrário, informa o problema genérico. Cada resposta leva a um único caminho.

### 1.2 Ponto de atenção em teste de software

Se o usuário digita um valor negativo, como `-50`, o `if` falha (`-50 > 0` é `False`), o `elif` também falha (`-50 == 0` é `False`), e o código cai no `else`. A mensagem exibida é "Saldo insuficiente", mesmo que o problema real seja um valor inválido.

Esse caso mostra por que é importante separar as condições no código. Um teste de caixa-preta que espera a mensagem de valor inválido falharia, e o defeito estaria em uma regra mal separada. Um `elif` específico para valores negativos deixa a regra mais precisa.

## 2. Condicional aninhada (`if` dentro de `if`)

Uma condicional pode ficar dentro de outra. No exemplo com saldo de `2000000.0`, o `if` interno só é avaliado se o externo for verdadeiro:

```python
if(saldo >= saque and saque > 0):
    ...
    if(saque > 1000):
        print("Você sacou mais de 1000 reais, por favor, dirija-se ao caixa para pegar o seu dinheiro :)")
else:
    ...
```

Se o saque for `500`, o saque é feito sem a mensagem do caixa. Se for `1500`, o saque é feito e a orientação aparece. Se o `if` externo for `False`, o código pula para o `else` externo, sem testar `saque > 1000`.

## 3. Expressão condicional em uma linha

A expressão condicional, chamada na prática de operador ternário, retorna um de dois valores em uma única linha:

```python
status = "Sucesso" if (saldo >= saque and saque > 0) else "Falha"
```

A condição fica no meio. Se for `True`, o resultado é o valor antes do `if`. Se for `False`, é o valor depois do `else`. É útil para atribuições simples, como definir um status ou uma flag de teste, e evita escrever um bloco de `if` e `else` só para preencher uma variável.

## 4. Indentação e formatação

* **Indentação obrigatória:** em Python, os espaços no início da linha definem a qual bloco ela pertence. Uma linha desalinhada pode mudar o comportamento do programa, ou gerar `IndentationError`.
* **Parênteses nas condições:** escrever `if saldo >= saque and saque > 0:`, sem parênteses externos, é o estilo mais comum entre programadores Python. O PEP 8 não exige parênteses, mas eles não causam erro e deixam expressões longas mais legíveis.
* **Formatação de moeda:** `{saque}` mostra `200.0`. Com `{saque:.2f}`, o valor aparece com duas casas decimais, `200.00`.

## 5. Exemplos práticos de código

O código abaixo tem duas partes: a primeira usa `if`, `elif` e `else`, e a segunda usa um `if` aninhado e a expressão condicional. Ambas pedem o valor do saque no terminal.

```python


#Funcionamento do If/Else
saldo = 2000.0
saque = float(input("Digite o valor do saque: "))

if(saldo >= saque and saque > 0):
    print(f"{saque} reais sacado, seu saldo atual é de {saldo - saque} reais")
    print("Retire o seu cartão, e não esqueça o dinheiro :)")
elif(saque == 0):
    print("Você não pode sacar 0 reais, tente novamente com um valor maior que 0 :)")
else:
    print("Saldo insuficiente, tente novamente com um valor menor que o saldo :)")

    #If dentro de If
saldo = 2000000.0
saque = float(input("Digite o valor do saque: "))
if(saldo >= saque and saque > 0):
    print(f"{saque} reais sacado, seu saldo atual é de {saldo - saque} reais")
    print("Retire o seu cartão, e não esqueça o dinheiro :)")
    if(saque > 1000):
        print("Você sacou mais de 1000 reais, por favor, dirija-se ao caixa para pegar o seu dinheiro :)")
else:
    print("Saldo insuficiente, tente novamente com um valor menor que o saldo :)")


    status = "Sucesso" if (saldo >= saque and saque > 0) else "Falha"
    print(f"Status da operação: {status}")
```

**Atenção ao código acima:** as linhas de `status` e `print(f"Status da operação: ...")` estão indentadas dentro do `else` do segundo `if`. Por isso, só são executadas quando a condição é falsa. Nesse caso, `status` sempre vira `"Falha"`, e a expressão condicional não tem utilidade. Para o status valer para todas as operações, as linhas devem ficar fora do `if`, alinhadas à coluna zero:

```python
saldo = 2000000.0
saque = float(input("Digite o valor do saque: "))
if(saldo >= saque and saque > 0):
    print(f"{saque} reais sacado, seu saldo atual é de {saldo - saque} reais")
    print("Retire o seu cartão, e não esqueça o dinheiro :)")
    if(saque > 1000):
        print("Você sacou mais de 1000 reais, por favor, dirija-se ao caixa para pegar o seu dinheiro :)")
else:
    print("Saldo insuficiente, tente novamente com um valor menor que o saldo :)")

status = "Sucesso" if (saldo >= saque and saque > 0) else "Falha"
print(f"Status da operação: {status}")
```

## 6. Casos de teste

Os casos abaixo mostram qual caminho cada entrada percorre, nas duas partes do código.

**Primeira parte** (`saldo = 2000.0`):

| Saque | Caminho | Resultado |
|---|---|---|
| `500` | `if` | Saque de 500.0 reais, saldo restante de 1500.0 |
| `0` | `elif` | Mensagem de que não é possível sacar zero |
| `-50` | `else` | "Saldo insuficiente", mas o problema é o valor negativo |
| `2500` | `else` | "Saldo insuficiente" (correto) |

**Segunda parte** (`saldo = 2000000.0`, sem `elif`):

| Saque | Caminho | Resultado |
|---|---|---|
| `500` | `if`, sem aviso do caixa | Saque feito |
| `1500` | `if`, com aviso do caixa | Saque feito com orientação para o caixa |
| `0` | `else` | "Saldo insuficiente", mas o problema é o valor zero |
| `-50` | `else` | "Saldo insuficiente", mas o problema é o valor negativo |

Na segunda parte, o código não tem `elif`, então zero e valores negativos caem no mesmo `else` de falta de saldo. Esse é o mesmo problema da primeira parte, em uma versão sem a separação das condições.

## 7. Resumo

| Estrutura | Quando usar | Exemplo |
|---|---|---|
| `if` | Caminho principal | `if saque > 0:` |
| `elif` | Outro caso, testado só se o anterior for falso | `elif saque == 0:` |
| `else` | Caminho padrão | `else:` |
| `if` aninhado | Verificação que depende de outra já aprovada | `if saque > 1000:` dentro do `if` externo |
| Expressão condicional | Atribuir um de dois valores | `"Sucesso" if ok else "Falha"` |