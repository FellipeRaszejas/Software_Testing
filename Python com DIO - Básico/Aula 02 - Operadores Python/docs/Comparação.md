# Operadores de Comparação em Python

Este guia explica os operadores de comparação do Python, que sempre retornam um booleano, a comparação encadeada e por que os casos de fronteira revelam bugs em regras de negócio, com um exemplo de validação de saque.

## Sumário

1. [Operadores de comparação](#1-operadores-de-comparação)
   - [Exemplo cotidiano](#11-exemplo-cotidiano)
   - [Erro comum: `=` no lugar de `==`](#12-erro-comum--no-lugar-de-)
2. [Comparação encadeada](#2-comparação-encadeada)
3. [Casos de fronteira em teste de software](#3-casos-de-fronteira-em-teste-de-software)
4. [Exemplos práticos de código](#4-exemplos-práticos-de-código)
5. [Resumo](#5-resumo)

## 1. Operadores de comparação

Qualquer comparação entre dois valores produz `True` ou `False`, que são valores do tipo `bool`.

| Operador | Significado | Exemplo | Resultado |
|---|---|---|---|
| `==` | Igual a | `450 == 200` | `False` |
| `!=` | Diferente de | `450 != 200` | `True` |
| `>` | Maior que | `450 > 200` | `True` |
| `>=` | Maior ou igual a | `450 >= 450` | `True` |
| `<` | Menor que | `450 < 200` | `False` |
| `<=` | Menor ou igual a | `200 <= 200` | `True` |

`>=` e `<=` são muito usados em limites, como saldo mínimo ou nota mínima de aprovação.

### 1.1 Exemplo cotidiano

Pense em um caixa eletrônico. Ele libera o saque somente se o valor pedido for menor ou igual ao saldo da conta. Essa pergunta é uma comparação, e a resposta é `True` ou `False`.

### 1.2 Erro comum: `=` no lugar de `==`

O sinal `=` faz atribuição, e não comparação. Escrever `if saldo = 450:` gera um `SyntaxError`, porque o Python não aceita atribuição dentro dessa condição. Para comparar, use `==`.

## 2. Comparação encadeada

O Python permite escrever intervalos diretamente:

```python
0 < saque <= saldo
```

Essa expressão é equivalente a `(0 < saque) and (saque <= saldo)`. Ela deixa a regra mais legível, porque reproduz a forma matemática do intervalo. A variável `saque` é avaliada uma única vez.

## 3. Casos de fronteira em teste de software

Um caso de fronteira é um valor no limite exato de uma regra, como `saque == saldo`. Testar esse ponto costuma revelar bugs de quem usou `>` onde deveria ter usado `>=`.

Por exemplo, se a regra é "o saque é permitido quando o valor não ultrapassa o saldo", um saque igual ao saldo deve ser permitido. Se o código usa `saque < saldo`, o saque total é bloqueado indevidamente. Por isso, todo teste de limite deve incluir o valor exato da fronteira.

## 4. Exemplos práticos de código

O código abaixo pode ser executado para testar os operadores e um cenário de saque com casos de fronteira.

```python
# =====================================================================
# 1. SEU EXEMPLO CORRIGIDO E TESTADO
# =====================================================================
saldo = 450
saque = 200

print(f"saldo ({saldo}) == saque ({saque}) [igual]:      {saldo == saque}")
print(f"saldo ({saldo}) >  saque ({saque}) [maior]:      {saldo > saque}")
print(f"saldo ({saldo}) >= saque ({saque}) [maior/igual]:{saldo >= saque}")
print(f"saldo ({saldo}) <  saque ({saque}) [menor]:      {saldo < saque}")
print(f"saldo ({saldo}) <= saque ({saque}) [menor/igual]:{saldo <= saque}")
print(f"saldo ({saldo}) != saque ({saque}) [diferente]:  {saldo != saque}\n")


# =====================================================================
# 2. APLICANDO EM UM CENÁRIO DE TESTE DE SAQUE (INCLUINDO CASO DE BORDA)
# =====================================================================
def pode_sacar(saldo_atual: float, valor_saque: float) -> bool:
    """Retorna True se o saque for positivo e não ultrapassar o saldo."""
    return (valor_saque > 0) and (valor_saque <= saldo_atual)

cenarios_saque = [
    (450, 200),  # Saque menor que o saldo
    (450, 450),  # Caso de fronteira: saque igual ao saldo total
    (450, 500),  # Saque maior que o saldo
    (450, 0),    # Valor zerado
    (450, -50),  # Valor negativo
]

for saldo_teste, saque_teste in cenarios_saque:
    resultado = pode_sacar(saldo_teste, saque_teste)
    print(
        f"Saldo={saldo_teste} | Saque={saque_teste} -> "
        f"Permitido? {resultado} (tipo: {type(resultado).__name__})"
    )
```

## 5. Resumo

| Conceito | Regra | Exemplo | Resultado |
|---|---|---|---|
| Comparação | Sempre retorna `bool` | `450 > 200` | `True` |
| Atribuição | `=` não compara | `saldo = 450` | Não retorna valor de comparação |
| Igualdade | `==` compara, `!=` diferencia | `450 == 450` | `True` |
| Comparação encadeada | Intervalo em uma expressão | `0 < 200 <= 450` | `True` |
| Fronteira | Testar o valor exato do limite | `450 >= 450` | `True` |