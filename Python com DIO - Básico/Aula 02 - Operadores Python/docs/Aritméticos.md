# Operadores Aritméticos e Precedência em Python

Este guia apresenta os operadores aritméticos do Python, a ordem em que eles são avaliados (precedência) e como essa ordem afeta o resultado de uma expressão, com exemplos de testes.

## Sumário

1. [Operadores aritméticos](#1-operadores-aritméticos)
   - [Exemplo cotidiano](#11-exemplo-cotidiano)
2. [Precedência de operadores](#2-precedência-de-operadores)
   - [Associatividade](#21-associatividade)
   - [Sinal negativo e exponenciação](#22-sinal-negativo-e-exponenciação)
3. [Analisando uma expressão](#3-analisando-uma-expressão)
4. [Exemplos práticos de código](#4-exemplos-práticos-de-código)
5. [Resumo](#5-resumo)

## 1. Operadores aritméticos

| Operador | Nome | Função | Exemplo | Resultado |
|---|---|---|---|---|
| `+` | Adição | Soma valores numéricos. Também concatena sequências (`str` ou `list`) | `15 + 1` | `16` |
| `-` | Subtração | Subtrai o valor da direita do valor da esquerda. Também indica sinal negativo (`-5`) | `30 - 15` | `15` |
| `*` | Multiplicação | Multiplica valores numéricos. Também repete sequências | `1 * 30` | `30` |
| `/` | Divisão real | Divide e sempre retorna `float` | `30 / 2` | `15.0` |
| `//` | Divisão inteira | Divide e descarta a parte decimal | `30 // 4` | `7` |
| `%` | Módulo (resto) | Retorna o resto de uma divisão inteira | `30 % 4` | `2` |
| `**` | Exponenciação | Eleva a base ao expoente | `2 ** 3` | `8` |

**Usos em teste de software:** o módulo `%` verifica paridade (`n % 2 == 0`), múltiplos (`n % 5 == 0`) e ciclos, como alternar casos de teste entre dois ambientes. A repetição com `*` gera separadores em relatórios, como `"-" * 40`.

### 1.1 Exemplo cotidiano

Pense em uma loja que vende pacotes de 4 unidades. Se um cliente pede 30 unidades, o módulo `30 % 4` mostra quantas sobram fora dos pacotes completos (2 unidades), e a divisão inteira `30 // 4` mostra quantos pacotes completos existem (7).

## 2. Precedência de operadores

A precedência define a ordem em que as operações são avaliadas, do primeiro ao último nível. Os operadores de um mesmo nível são avaliados da esquerda para a direita.

| Ordem | Operador | Descrição |
|---|---|---|
| 1 | `()` | Parênteses |
| 2 | `**` | Exponenciação |
| 3 | `*`, `/`, `//`, `%` | Multiplicação, divisões e módulo |
| 4 | `+`, `-` | Adição e subtração |

Você sempre pode usar parênteses para deixar a intenção explícita e legível.

**Por que importa:** a precedência segue a matemática tradicional. Uma expressão sem parênteses pode ter um resultado diferente do que você pretendia. Em teste de software, esse tipo de erro é um bug clássico de regra de negócio.

### 2.1 Associatividade

Operadores do mesmo nível são avaliados da esquerda para a direita. A exceção é `**`, que é avaliado da direita para a esquerda:

```python
print(2 ** 3 ** 2)    # 2 ** (3 ** 2) = 2 ** 9 = 512
print((2 ** 3) ** 2)  # 8 ** 2 = 64
```

### 2.2 Sinal negativo e exponenciação

O sinal negativo unário (como `-5`) tem prioridade maior que `*` e `/`, mas menor que `**`. Por isso, `-2 ** 2` é avaliado como `-(2 ** 2)`, e o resultado é `-4`, e não `4`. Para elevar `-2` ao quadrado, use parênteses: `(-2) ** 2`, que resulta em `4`.

## 3. Analisando uma expressão

Considere a expressão `produto_1 + produto_2 * produto_3`, com `produto_1 = 15`, `produto_2 = 1` e `produto_3 = 30`.

Como `*` tem precedência maior que `+`, o Python calcula primeiro `1 * 30 = 30` e depois soma `15 + 30 = 45`. O resultado seria `480` apenas se a intenção fosse `(15 + 1) * 30`, e nesse caso os parênteses são obrigatórios.

Na expressão condicional dentro da f-string, `'Sim' if produto_3 / 2 == produto_1 else 'Não'`, a divisão `produto_3 / 2` resulta em `15.0`. Como `15.0 == 15` é verdadeiro, o resultado é `'Sim'`.

## 4. Exemplos práticos de código

O código abaixo pode ser executado para testar os operadores e a precedência.

```python
# =====================================================================
# 1. SEU CÓDIGO BASE
# =====================================================================
produto_1 = 15
produto_2 = 1
produto_3 = 30

print("O valor do produto 1 é:", produto_1)
print("O valor do produto 2 é:", produto_2)
print("O valor do produto 3 é:", produto_3)

# Precedência: '*' é executado antes de '+' -> 15 + (1 * 30) = 45
print(f"A compra deu {produto_1 + produto_2 * produto_3}")

# Comparando com uso explícito de parênteses para alterar a ordem:
print(f"Com parênteses (produto_1 + produto_2) * produto_3: {(produto_1 + produto_2) * produto_3}")

print("-" * 62)

# Expressão condicional (if/else inline) comparando metade do produto 3 com produto 1:
print(
    f"A metade do valor do produto 3 é igual ao valor do produto 1? "
    f"{'Sim' if produto_3 / 2 == produto_1 else 'Não'}"
)

print("-" * 62)


# =====================================================================
# 2. APLICANDO TODOS OS OPERADORES: +, -, *, /, %, **
# =====================================================================
soma_total = produto_1 + produto_2 + produto_3
diferenca_3_e_1 = produto_3 - produto_1
multiplicacao_teste = produto_1 * produto_2
divisao_real = produto_3 / 2
resto_divisao = produto_3 % 4
potencia_teste = produto_2 ** 5  # 1 elevado a 5 = 1

print(f"Soma (+): {soma_total}")
print(f"Subtração (-): {produto_3} - {produto_1} = {diferenca_3_e_1}")
print(f"Multiplicação (*): {produto_1} * {produto_2} = {multiplicacao_teste}")
print(f"Divisão (/): {produto_3} / 2 = {divisao_real} (tipo: {type(divisao_real).__name__})")
print(f"Módulo (%): {produto_3} % 4 = {resto_divisao} (resto da divisão)")
print(f"Exponenciação (**): {produto_2} ** 5 = {potencia_teste}")

# Exemplo extra de precedência combinando **, %, * e +:
resultado_combinado = produto_1 + (produto_3 % 8) * (2 ** 2)
print(f"Expressão combinada: {resultado_combinado}")
```

## 5. Resumo

| Conceito | Regra | Exemplo | Resultado |
|---|---|---|---|
| Divisão real | Sempre retorna `float` | `30 / 2` | `15.0` |
| Divisão inteira | Descarta a parte decimal | `30 // 4` | `7` |
| Módulo | Resto da divisão inteira | `30 % 4` | `2` |
| Precedência | `*` antes de `+` | `15 + 1 * 30` | `45` |
| Parênteses | Mudam a ordem | `(15 + 1) * 30` | `480` |
| Exponenciação | Avaliada antes de `*` | `2 * 3 ** 2` | `18` |
| Sinal negativo com `**` | `-` é aplicado depois do `**` | `-2 ** 2` | `-4` |