# Operadores de Identidade em Python: `is` e `is not`

Este guia explica a diferença entre identidade (`is`) e igualdade de valor (`==`), quando usar cada um, e por que confundi-los é um erro comum em testes.

## Sumário

1. [O que `is` e `is not` verificam](#1-o-que-is-e-is-not-verificam)
   - [Exemplo cotidiano](#11-exemplo-cotidiano)
2. [Identidade (`is`) versus igualdade (`==`)](#2-identidade-is-versus-igualdade-)
   - [Exemplo com listas](#21-exemplo-com-listas)
   - [Erro comum em testes](#22-erro-comum-em-testes)
3. [Quando usar `is` corretamente](#3-quando-usar-is-corretamente)
4. [Exemplos práticos de código](#4-exemplos-práticos-de-código)
5. [Resumo](#5-resumo)

## 1. O que `is` e `is not` verificam

Os operadores `is` e `is not` comparam a **identidade** de dois objetos, ou seja, se os dois nomes apontam para o mesmo objeto na memória. Isso equivale a comparar os `id()` dos objetos.

| Expressão | Resultado | Significado |
|---|---|---|
| `a is b` | `True` | `a` e `b` são o mesmo objeto (`id(a) == id(b)`) |
| `a is not b` | `True` | `a` e `b` são objetos diferentes (`id(a) != id(b)`) |

### 1.1 Exemplo cotidiano

Pense em duas pessoas com o mesmo nome e a mesma idade. Elas são iguais em valor, porque as informações coincidem. Mas são duas pessoas diferentes. Já uma pessoa com dois apelidos é uma só, e os dois apelidos apontam para ela. Com objetos, `==` compara as informações, e `is` pergunta se é a mesma pessoa.

## 2. Identidade (`is`) versus igualdade (`==`)

* `==` (igualdade): pergunta "os valores são iguais?".
* `is` (identidade): pergunta "são exatamente o mesmo objeto na memória?".

Dois objetos podem ter valores iguais (`==` é `True`) e ocupar espaços diferentes na memória (`is` é `False`).

### 2.1 Exemplo com listas

```python
lista_a = [1, 2, 3]
lista_b = [1, 2, 3]
# lista_a == lista_b -> True (mesmo conteúdo)
# lista_a is lista_b -> False (duas listas independentes na memória)
```

### 2.2 Erro comum em testes

Confundir `is` com `==` é um bug clássico em testes. Por exemplo, escrever `resultado is "OK"` em vez de `resultado == "OK"` pode dar resultado inconsistente, porque depende de como a string foi criada ou manipulada.

Além disso, o Python 3.8 em diante emite um `SyntaxWarning` quando `is` é usado com um literal, como `"OK"` ou `10`, justamente para alertar sobre esse erro. Para comparar valores, use sempre `==`.

## 3. Quando usar `is` corretamente

A forma mais comum e segura de usar `is` é comparar com `None`, porque existe apenas um objeto `None` no interpretador:

```python
if resposta is None:
    ...

if erro is not None:
    ...
```

Outro caso de uso é verificar se duas variáveis referenciam o mesmo objeto. Por exemplo, após `nome = curso`, as duas variáveis apontam para o mesmo objeto, e `curso is nome` é `True`.

Em atribuições múltiplas, como `saldo, limite = 200, 300`, cada variável recebe um valor próprio. Como `200` e `300` são valores diferentes, `saldo is limite` é `False`.

## 4. Exemplos práticos de código

O código abaixo pode ser executado para comparar `is` e `==` e para testar o uso de `None`.

```python
# =====================================================================
# 1. SEU EXEMPLO COM is, is not E ATRIBUIÇÃO MÚLTIPLA
# =====================================================================
curso = "SENAI"
nome = curso

saldo, limite = 200, 300

print(f"id(curso): {id(curso)} | id(nome): {id(nome)}")
print(f"curso is nome:     {curso is nome}")      # True (mesmo objeto)
print(f"curso is not nome: {curso is not nome}")  # False

print(f"\nid(saldo): {id(saldo)} | id(limite): {id(limite)}")
print(f"saldo is limite:   {saldo is limite}")    # False (objetos diferentes)\n")


# =====================================================================
# 2. DIFERENÇA ENTRE == (VALOR) E is (MESMO OBJETO NA MEMÓRIA)
# =====================================================================
lista_esperada = ["CT01", "CT02"]
lista_obtida = ["CT01", "CT02"]
referencia_obtida = lista_obtida

print(f"Valores iguais (lista_esperada == lista_obtida): {lista_esperada == lista_obtida}")
print(f"Mesma memória  (lista_esperada is lista_obtida): {lista_esperada is lista_obtida}")
print(f"Mesma memória  (referencia_obtida is lista_obtida): {referencia_obtida is lista_obtida}\n")


# =====================================================================
# 3. USO PRÁTICO EM TESTES: VERIFICANDO None COM is / is not
# =====================================================================
def buscar_defeito(codigo_bug: int):
    """Simula busca de bug: retorna descrição ou None se não encontrado."""
    bugs_conhecidos = {101: "Falha no login", 102: "Timeout na API"}
    return bugs_conhecidos.get(codigo_bug)

for codigo in [101, 999]:
    defeito = buscar_defeito(codigo)
    if defeito is None:
        print(f"Bug {codigo}: nenhum registro encontrado (defeito is None -> True)")
    else:
        print(f"Bug {codigo}: encontrado -> '{defeito}' (defeito is not None -> True)")
```

## 5. Resumo

| Operador | Pergunta | Quando usar |
|---|---|---|
| `==` | Os valores são iguais? | Comparar conteúdo: números, textos, listas |
| `!=` | Os valores são diferentes? | Comparar conteúdo diferente |
| `is` | É o mesmo objeto na memória? | Comparar com `None` e verificar referências |
| `is not` | É um objeto diferente? | Verificar se um valor existe, como `is not None` |