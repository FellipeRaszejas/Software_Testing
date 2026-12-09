# Conversão de Tipos em Python

Este guia explica como converter valores entre `int`, `float` e `str` com as funções embutidas do Python, o que acontece em cada conversão e por que algumas conversões falham, com exemplos de tratamento de erro.

## Sumário

1. [Conversão explícita e divisão](#1-conversão-explícita-e-divisão)
   - [Exemplo cotidiano](#11-exemplo-cotidiano)
   - [Divisão real e divisão inteira](#12-divisão-real-e-divisão-inteira)
2. [Conversões comuns](#2-conversões-comuns)
3. [Quando a conversão não é válida](#3-quando-a-conversão-não-é-válida)
4. [Exemplos práticos de código](#4-exemplos-práticos-de-código)
5. [Resumo](#5-resumo)

## 1. Conversão explícita e divisão

Quando você escreve `preco = 10`, o valor é um `int`. Para trabalhar com casas decimais, é comum convertê-lo explicitamente para `float` com a função `float()`.

```python
preco = 10          # int
preco = float(preco)  # float: 10.0
preco = preco / 2     # float: 5.0
```

### 1.1 Exemplo cotidiano

Pense em uma receita de bolo escrita para 10 unidades de farinha. Se você quer dividir a receita em duas partes, o resultado pode ter metade de uma unidade. Um número inteiro não representa essa metade, então a conversão para decimal (`float`) é o que permite registrar o valor exato.

### 1.2 Divisão real e divisão inteira

A divisão `/` sempre retorna um `float`, mesmo quando o resultado é exato. Por isso, a conversão `float(preco)` não é obrigatória para obter um decimal: `10 / 2` já resulta em `5.0`.

A divisão `//` (divisão inteira) descarta a parte decimal. Quando os operandos são `float`, o resultado continua sendo `float`:

| Expressão | Resultado | Tipo |
|---|---|---|
| `5 / 2` | `2.5` | `float` |
| `5 // 2` | `2` | `int` |
| `10.0 // 2` | `5.0` | `float` |
| `9.0 // 2` | `4.0` | `float` |

## 2. Conversões comuns

| Conversão | Exemplo | Resultado | Observação |
|---|---|---|---|
| `float` → `int` | `int(9.8)` | `9` | Trunca: corta as casas decimais, não arredonda |
| `float` → `int` | `int(-9.8)` | `-9` | O corte acontece em direção ao zero |
| `int` → `str` | `str(10)` | `"10"` | Útil para concatenar em mensagens e logs |
| `float` → `str` | `str(10.5)` | `"10.5"` | Útil para concatenar em mensagens e logs |
| `str` → `int` | `int("42")` | `42` | O texto precisa representar um inteiro |
| `str` → `float` | `float("19.90")` | `19.9` | Zeros à direita não aparecem na impressão |

**Atenção ao arredondamento:** `int()` não arredonda. Para arredondar, use `round()`, como em `round(9.8)`, que resulta em `10`.

## 3. Quando a conversão não é válida

Textos que não representam um número, como `"abc"` ou `"dez"`, geram um `ValueError` quando convertidos para número.

Esse comportamento é uma fonte comum de bugs em teste de software, quando uma entrada do usuário ou de uma API chega fora do formato esperado.

| Conversão | Resultado | Motivo |
|---|---|---|
| `int("10")` | `10` | Texto de inteiro válido |
| `int("10.5")` | `ValueError` | Texto com ponto decimal não é inteiro |
| `int(float("10.5"))` | `10` | Converte para decimal primeiro, depois trunca |
| `float("1,5")` | `ValueError` | O Python espera ponto como separador decimal, e não vírgula |
| `float("1.5")` | `1.5` | Formato aceito pelo Python |

Para receber dados com vírgula, como em formatos brasileiros, é preciso substituir a vírgula por ponto antes da conversão, por exemplo com `float("1,5".replace(",", "."))`.

Para tratar a falha sem interromper o programa, use `try` e `except`, como no exemplo da seção 4.

## 4. Exemplos práticos de código

O código abaixo pode ser copiado e executado para testar as conversões.

```python
# =====================================================================
# 1. SEU EXEMPLO APROFUNDADO: int -> float e divisão
# =====================================================================
preco = 10
print(f"Inicial: {preco} | Tipo: {type(preco)}")

preco = float(preco)
print(f"Após float(preco): {preco} | Tipo: {type(preco)}")

preco = preco / 2
print(f"Após preco / 2: {preco} | Tipo: {type(preco)}")

# Comparando divisão real (/) vs divisão inteira (//):
print(f"Divisão real (5 / 2): {5 / 2}")
print(f"Divisão inteira (5 // 2): {5 // 2}\n")


# =====================================================================
# 2. CONVERSÕES COMUNS: float -> int, int -> str, float -> str
# =====================================================================
# float -> int (corta as casas decimais, não arredonda)
nota_float = 8.9
nota_int = int(nota_float)
print(f"float -> int: int({nota_float}) = {nota_int} | Tipo: {type(nota_int)}")

# int -> str
codigo_erro = 404
mensagem_erro = "Erro HTTP: " + str(codigo_erro)
print(f"int -> str: '{mensagem_erro}' | Tipo: {type(mensagem_erro)}")

# float -> str
valor_frete = 15.75
texto_frete = "Frete: R$ " + str(valor_frete)
print(f"float -> str: '{texto_frete}' | Tipo: {type(texto_frete)}\n")


# =====================================================================
# 3. QUANDO NÃO É VÁLIDO (Tratando erro com try / except)
# =====================================================================
entradas_teste = ["25.5", "abc", "10,5", "100"]

for entrada in entradas_teste:
    try:
        numero = float(entrada)
        print(f"[OK] '{entrada}' convertido para float -> {numero}")
    except ValueError:
        print(f"[ERRO] '{entrada}' NÃO pode ser convertido diretamente para float (ValueError)")
```

## 5. Resumo

| Operação | Função | Resultado com `"10"` ou `10` | Falha quando |
|---|---|---|---|
| Para inteiro | `int()` | `10` | Texto com decimal ou letras |
| Para decimal | `float()` | `10.0` | Texto com letras ou vírgula decimal |
| Para texto | `str()` | `"10"` | Nunca falha |
| Arredondar | `round()` | `10` (de `9.8`) | Não se aplica |