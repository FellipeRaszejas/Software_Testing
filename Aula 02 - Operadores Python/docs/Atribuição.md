# Operadores de Atribuição em Python

Este guia explica a atribuição simples e a atribuição composta em Python, mostra como elas se relacionam com as operações aritméticas e discute por que converter valores negativos automaticamente pode esconder bugs em testes.

## Sumário

1. [Atribuição simples e atribuição composta](#1-atribuição-simples-e-atribuição-composta)
   - [Exemplo cotidiano](#11-exemplo-cotidiano)
   - [Atenção com listas](#12-atenção-com-listas)
2. [Converter valores negativos para positivos](#2-converter-valores-negativos-para-positivos)
   - [Por que `+=` não resolve](#21-por-que--não-resolve)
   - [Formas de converter](#22-formas-de-converter)
   - [Cuidado em testes](#23-cuidado-em-testes)
3. [Acumuladores em testes](#3-acumuladores-em-testes)
4. [Exemplos práticos de código](#4-exemplos-práticos-de-código)
5. [Resumo](#5-resumo)

## 1. Atribuição simples e atribuição composta

| Operador | Função | Exemplo | Equivalente a |
|---|---|---|---|
| `=` | Atribuição simples: define ou sobrescreve o valor | `saldo = 500` | — |
| `+=` | Soma e salva na mesma variável | `saldo += 200` | `saldo = saldo + 200` |
| `-=` | Subtrai e salva na mesma variável | `saldo -= 200` | `saldo = saldo - 200` |
| `*=` | Multiplica e salva na mesma variável | `saldo *= 2` | `saldo = saldo * 2` |
| `/=` | Divide e salva na mesma variável | `saldo /= 5` | `saldo = saldo / 5` |
| `//=` | Divisão inteira e salva na mesma variável | `pontos //= 3` | `pontos = pontos // 3` |
| `%=` | Resto da divisão e salva na mesma variável | `pontos %= 10` | `pontos = pontos % 10` |
| `**=` | Potência e salva na mesma variável | `pontos **= 2` | `pontos = pontos ** 2` |

A atribuição composta lê o valor atual da variável, aplica a operação com o valor da direita e guarda o resultado na mesma variável. Como `/` sempre retorna `float`, `saldo /= 5` também transforma o valor em decimal.

### 1.1 Exemplo cotidiano

Pense no saldo de uma conta. Quando você faz um depósito de 200, o novo saldo é o saldo anterior mais 200. Escrever `saldo += 200` expressa exatamente essa ideia: atualizar o valor atual, e não recalcular tudo do zero.

### 1.2 Atenção com listas

Para objetos mutáveis, como listas, `+=` altera o próprio objeto, e não cria um novo. Se outra variável aponta para a mesma lista, ela também é alterada:

```python
a = [1]
b = a
a += [2]
print(b)  # [1, 2]: b também mudou, porque é o mesmo objeto
```

Para números, que são imutáveis, esse efeito não acontece: a variável passa a apontar para um novo valor.

## 2. Converter valores negativos para positivos

Uma ideia comum é fazer com que valores negativos sejam sempre tratados como positivos. Antes de aplicar a solução, é importante entender por que a atribuição composta sozinha não resolve.

### 2.1 Por que `+=` não resolve

Somar um valor a um número negativo não o torna positivo. Se `valor = -25` e você faz `valor += 10`, o resultado é `-15`, que ainda é negativo.

### 2.2 Formas de converter

Para transformar um número negativo no seu equivalente positivo (como `-25` em `25`), há duas formas:

* **Função `abs()`:** retorna o valor absoluto. `valor = abs(valor)`.
* **Multiplicação por `-1`:** quando o valor é menor que zero, inverte o sinal. `if valor < 0: valor *= -1`.

### 2.3 Cuidado em testes

Converter valores negativos em silêncio pode esconder bugs. Se a regra de negócio diz que o valor não pode ser negativo, o correto é **rejeitar** a entrada, e não corrigi-la. Caso contrário, um teste que enviou `-15` passaria como se o sistema tivesse aceitado um valor válido, e o defeito na validação não seria encontrado.

Use a conversão apenas quando a regra de negócio exigir esse comportamento explicitamente, e registre a conversão, como no exemplo da seção 4.

## 3. Acumuladores em testes

A atribuição composta é muito útil para acumular valores ao longo de vários casos de teste:

```python
total_erros += 1
tempo_total_ms += duracao
```

Esse padrão mantém contadores de falhas, somas de tempo de execução e totais de cenários sem precisar repetir o nome da variável na expressão.

## 4. Exemplos práticos de código

O código abaixo pode ser executado para testar a atribuição composta, os demais operadores compostos e a conversão de valores negativos.

```python
# =====================================================================
# 1. SEU EXEMPLO PASSO A PASSO COM ATRIBUIÇÃO COMPOSTA
# =====================================================================
saldo = 500
print(f"Inicial:     saldo = {saldo} (tipo: {type(saldo).__name__})")

saldo += 200  # 500 + 200 = 700
print(f"Após += 200: saldo = {saldo}")

saldo -= 200  # 700 - 200 = 500
print(f"Após -= 200: saldo = {saldo}")

saldo *= 2    # 500 * 2 = 1000
print(f"Após *= 2:   saldo = {saldo}")

saldo /= 5    # 1000 / 5 = 200.0 (float)
print(f"Após /= 5:   saldo = {saldo} (tipo: {type(saldo).__name__})\n")


# =====================================================================
# 2. OUTROS OPERADORES COMPOSTOS ÚTEIS (//=, %=, **=)
# =====================================================================
pontos = 10
pontos **= 2  # 10 ** 2 = 100
pontos //= 3  # 100 // 3 = 33
pontos %= 10  # 33 % 10 = 3
print(f"Pontos após **=, //= e %=: {pontos}\n")


# =====================================================================
# 3. "DESNEGATIVAR" VALORES (abs() e *= -1) + CONTADOR EM TESTES
# =====================================================================
valores_enviados = [-15, 40, -8.5, 0, -100]
total_ajustados = 0

for v in valores_enviados:
    valor_ajustado = v
    if valor_ajustado < 0:
        valor_ajustado *= -1  # ou abs(valor_ajustado)
        total_ajustados += 1
    print(f"Enviado: {v:>6} -> Positivo/Zero: {valor_ajustado:>6}")

print(f"\nQuantidade de valores negativos convertidos: {total_ajustados}")
```

## 5. Resumo

| Conceito | Regra | Exemplo | Resultado |
|---|---|---|---|
| Atribuição simples | Define ou sobrescreve | `saldo = 500` | `500` |
| Atribuição composta | Opera e guarda na mesma variável | `saldo += 200` | `700` |
| Divisão composta | `/=` retorna `float` | `saldo /= 5` | `200.0` |
| Conversão de negativo | `abs()` ou `*= -1` | `abs(-25)` | `25` |
| Acumulador | Soma a cada caso de teste | `total_erros += 1` | Aumenta em 1 |