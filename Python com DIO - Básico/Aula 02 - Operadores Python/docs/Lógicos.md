# Operadores Lógicos em Python

Este guia explica os operadores lógicos `and`, `or` e `not`. Ele mostra como combiná-los com os operadores de comparação para validar regras, por exemplo as de um saque bancário. Também cobre a ordem de avaliação, a avaliação de curto-circuito e o comportamento particular do Python de `and`/`or` retornarem valores que não são `bool`. No final, mostra como testar regras com várias condições.

## Sumário

1. [O que são](#1-o-que-são)
2. [Tabelas-verdade](#2-tabelas-verdade)
3. [Combinando com comparações: regra de saque](#3-combinando-com-comparações-regra-de-saque)
4. [not: inverter um resultado](#4-not-inverter-um-resultado)
5. [Precedência e parênteses](#5-precedência-e-parênteses)
6. [Avaliação de curto-circuito](#6-avaliação-de-curto-circuito)
7. [Valores truthy e falsy](#7-valores-truthy-e-falsy)
8. [and e or retornam um dos operandos](#8-and-e-or-retornam-um-dos-operandos)
9. [Correção das anotações e do material da DIO](#9-correção-das-anotações-e-do-material-da-dio)
10. [Testando regras com várias condições](#10-testando-regras-com-várias-condições)
11. [Comparação com Java](#11-comparação-com-java)
12. [Tabela-resumo](#12-tabela-resumo)

> Todos os resultados mostrados foram conferidos no Python 3.13. Os blocos de código podem ser rodados na ordem, num terminal (`python`) ou num arquivo `.py`.

---

## 1. O que são

**Operadores lógicos** combinam ou invertem valores verdadeiro/falso (`True`/`False`). Eles servem para montar uma decisão a partir de várias condições.

| Operador | Nome | Resultado `True` quando... | Pergunta do dia a dia |
|---|---|---|---|
| `and` | E (conjunção) | **Todas** as condições são verdadeiras | "Tem saldo **e** está dentro do limite?" |
| `or` | OU (disjunção) | **Pelo menos uma** condição é verdadeira | "Paga em dinheiro **ou** no cartão?" |
| `not` | NÃO (negação) | A condição é **falsa** (inverte) | "**Não** está bloqueado?" |

Os operadores lógicos quase sempre aparecem junto dos **operadores de comparação**, que produzem os `True`/`False` a serem combinados:

| Comparação | Significado | Exemplo |
|---|---|---|
| `==` | Igual | `saque == 200` |
| `!=` | Diferente | `status != "bloqueado"` |
| `>` / `<` | Maior / menor | `saldo > 0` |
| `>=` / `<=` | Maior ou igual / menor ou igual | `saldo >= saque` |

**Exemplo cotidiano:** a portaria de um evento. Para entrar, a pessoa precisa ter **ingresso E documento** (`and`). Para pagar o estacionamento, ela pode usar **Pix OU cartão** (`or`). E ela não entra se **estiver na lista de bloqueados** (`not`).

**Relação com a física e a eletrônica:** `and` funciona como duas chaves **em série** num circuito, em que a lâmpada só acende com as duas fechadas. `or` funciona como duas chaves **em paralelo**, em que qualquer uma fechada já acende a lâmpada. `not` é um **inversor**.

---

## 2. Tabelas-verdade

Uma **tabela-verdade** lista todas as combinações de entrada e o resultado de cada uma.

| A | B | `A and B` | `A or B` |
|---|---|---|---|
| `True` | `True` | `True` | `True` |
| `True` | `False` | `False` | `True` |
| `False` | `True` | `False` | `True` |
| `False` | `False` | `False` | `False` |

| A | `not A` |
|---|---|
| `True` | `False` |
| `False` | `True` |

```python
# Base: aula de operadores lógicos da DIO
assert (True and True and True) is True
assert (True and False and True) is False      # basta um False para o and ser False
assert (False and False and False) is False
assert (True or True or True) is True
assert (True or False or False) is True        # basta um True para o or ser True
assert (False or False or False) is False
```

**Para memorizar:**
- `and` só é `True` se **todos** forem `True`. Um único `False` derruba tudo.
- `or` só é `False` se **todos** forem `False`. Um único `True` basta.

---

## 3. Combinando com comparações: regra de saque

Valores do exemplo da aula, com `limite` sendo o **valor máximo permitido por saque**:

```python
saldo = 1000
saque = 200
limite = 100
```

### 3.1 Com and: as duas condições precisam ser verdadeiras

Regra: o saque é permitido se **houver saldo suficiente** **e** o valor **não passar do limite por saque**.

```python
tem_saldo = saldo >= saque          # 1000 >= 200 → True
dentro_do_limite = saque <= limite  # 200 <= 100  → False

assert tem_saldo is True
assert dentro_do_limite is False
assert (saldo >= saque and saque <= limite) is False   # True and False → False
```

| Condição | Expressão | Valor |
|---|---|---|
| Tem saldo? | `saldo >= saque` → `1000 >= 200` | `True` |
| Dentro do limite? | `saque <= limite` → `200 <= 100` | `False` |
| **Saque permitido?** | `True and False` | **`False`** |

O cliente tem dinheiro, mas pediu mais do que o limite por saque, então o saque é **negado**.

### 3.2 Com or: basta uma condição

```python
assert (saldo >= saque or saque <= limite) is True    # True or False → True
```

Com `or`, o saque seria **aprovado** só por haver saldo, ignorando o limite. Para essa regra de negócio, `or` seria um **defeito**. A escolha entre `and` e `or` não é detalhe de sintaxe: ela **é** a regra.

### 3.3 Nomear as condições deixa a regra legível

```python
def saque_permitido(saldo, saque, limite):
    tem_saldo = saldo >= saque
    dentro_do_limite = saque <= limite
    valor_positivo = saque > 0
    return valor_positivo and tem_saldo and dentro_do_limite


assert saque_permitido(1000, 200, 100) is False   # passou do limite
assert saque_permitido(1000, 100, 100) is True    # exatamente no limite
assert saque_permitido(50, 100, 100) is False     # sem saldo
assert saque_permitido(1000, 0, 100) is False     # valor zero
assert saque_permitido(1000, -50, 100) is False   # valor negativo
```

### 3.4 Comparação encadeada

O Python permite escrever uma faixa de valores como na matemática:

```python
saque = 50
assert (0 < saque <= limite) is True          # equivale a: 0 < saque and saque <= limite
assert (0 < 0 <= limite) is False
```

`a < b <= c` é avaliado como `a < b and b <= c`, com `b` calculado uma única vez. Java e JavaScript não têm essa forma: lá, `0 < x <= 100` não funciona como faixa.

---

## 4. not: inverter um resultado

`not` inverte um valor lógico: `True` vira `False`, e `False` vira `True`.

```python
assert (1 > 2) is False
assert (not 1 > 2) is True              # "não é verdade que 1 > 2" → True

assert (1000 > 1500) is False
assert (not 1000 > 1500) is True

bloqueado = False
assert (not bloqueado) is True          # "não está bloqueado"
```

**Como ler:** `not 1 > 2` é "**não é verdade que** 1 é maior que 2". Como 1 > 2 é falso, a negação é verdadeira.

### 4.1 `not` × `!=`

São operadores **diferentes**:

| Operador | Tipo | Recebe | O que faz | Exemplo |
|---|---|---|---|---|
| `not` | Lógico | **Um** valor | Inverte o valor lógico | `not True` → `False` |
| `!=` | Comparação | **Dois** valores | Pergunta se são **diferentes** | `1 != 2` → `True` |

```python
assert (1 != 2) is True            # 1 é diferente de 2?
assert (not 1 == 2) is True        # "não é verdade que 1 == 2": mesmo resultado, forma mais confusa
```

`!=` é o atalho para "não igual" (`a != b` equivale a `not a == b`), mas ele **compara dois valores**. Para inverter uma condição qualquer, como `not tem_saldo`, o operador é `not`.

### 4.2 Leis de De Morgan

Para negar uma condição composta, inverta cada parte **e troque** `and` ↔ `or`:

| Expressão | Equivale a |
|---|---|
| `not (A and B)` | `(not A) or (not B)` |
| `not (A or B)` | `(not A) and (not B)` |

```python
saldo, saque, limite = 1000, 200, 100

negado = not (saldo >= saque and saque <= limite)
reescrito = saldo < saque or saque > limite        # inverte cada comparação e troca and por or
assert negado == reescrito == True
```

Na prática, a regra de **recusa** de um saque é a negação da regra de aprovação. "Sem saldo **ou** acima do limite" é o contrário de "com saldo **e** dentro do limite".

---

## 5. Precedência e parênteses

Ordem de avaliação, da **maior** para a **menor** prioridade:

| Ordem | Operadores |
|---|---|
| 1 | Aritméticos (`*`, `/`, `+`, `-`) |
| 2 | Comparação (`==`, `!=`, `<`, `>`, `<=`, `>=`, `in`, `is`) |
| 3 | `not` |
| 4 | `and` |
| 5 | `or` |

Assim como a multiplicação vem antes da soma, **`and` vem antes de `or`**:

```python
assert (True or True and False) is True       # lido como: True or (True and False)
assert ((True or True) and False) is False    # os parênteses mudam o resultado
```

### 5.1 Exemplo da aula da DIO

```python
saldo = 1000
saque = 250
limite = 200
conta_especial = True

exp = saldo >= saque and saque <= limite or conta_especial and saldo >= saque
exp_2 = (saldo >= saque and saque <= limite) or (conta_especial and saldo >= saque)

conta_normal_com_saldo_suficiente = saldo >= saque and saque <= limite
conta_especial_com_saldo_suficiente = conta_especial and saldo >= saque
exp_3 = conta_normal_com_saldo_suficiente or conta_especial_com_saldo_suficiente

assert exp is exp_2 is exp_3 is True
```

As três formas dão o mesmo resultado, mas diferem em legibilidade:

| Forma | Legibilidade |
|---|---|
| `exp`, sem parênteses | Depende de lembrar que `and` vem antes de `or` |
| `exp_2`, com parênteses | Deixa a intenção explícita |
| `exp_3`, com variáveis nomeadas | ✅ A mais clara: cada parte da regra tem nome |

Regra do exemplo: o saque passa se for uma conta normal com saldo e dentro do limite, **ou** uma conta especial com saldo (a conta especial ignora o limite). Com `saque = 250` e `limite = 200`, a conta normal falharia, mas a conta especial aprova.

**Recomendação:** sempre que `and` e `or` aparecem na mesma expressão, use parênteses ou variáveis nomeadas, mesmo quando a precedência já daria o resultado certo.

---

## 6. Avaliação de curto-circuito

O Python **para de avaliar** assim que o resultado já está definido (*short-circuit evaluation*):

| Operador | Se o primeiro operando for... | O segundo... |
|---|---|---|
| `and` | Falso | **Não é avaliado**: o resultado já é falso |
| `or` | Verdadeiro | **Não é avaliado**: o resultado já é verdadeiro |

```python
chamadas = []

def consultar_banco():
    chamadas.append("consultou")
    return True

assert (False and consultar_banco()) is False
assert (True or consultar_banco()) is True
assert chamadas == []            # a função nunca foi executada
```

### 6.1 Uso prático: proteger a segunda condição

```python
def pode_sacar(conta, valor):
    return conta is not None and conta["saldo"] >= valor   # se conta for None, não acessa conta["saldo"]


assert pode_sacar(None, 100) is False                      # sem TypeError
assert pode_sacar({"saldo": 500}, 100) is True
```

Se a ordem fosse invertida (`conta["saldo"] >= valor and conta is not None`), uma `conta` igual a `None` causaria `TypeError` antes da verificação.

**Regra:** coloque primeiro a condição que **protege** a seguinte, e depois a condição mais **barata** (uma comparação simples antes de uma consulta ao banco de dados ou a uma API).

---

## 7. Valores truthy e falsy

Em Python, **qualquer valor** pode ser usado como condição. Os valores considerados falsos (*falsy*) são poucos, e todo o resto é verdadeiro (*truthy*):

| Falsy (tratados como `False`) | Exemplos de truthy |
|---|---|
| `False`, `None` | `True` |
| Zero: `0`, `0.0` | Qualquer número diferente de zero: `1`, `-5`, `0.1` |
| Coleções vazias: `""`, `[]`, `()`, `{}`, `set()` | Coleções com pelo menos um item: `"a"`, `[0]`, `" "` |

```python
assert not 0 and not "" and not [] and not None
assert bool(" ") is True         # um espaço não é texto vazio
assert bool("0") is True         # o texto "0" não é o número 0
assert bool("False") is True     # o texto "False" não é o booleano False
```

Os três últimos casos são fontes comuns de defeito quando os dados vêm de formulários, CSV ou JSON, porque ali tudo chega como **texto**.

---

## 8. and e or retornam um dos operandos

Diferente de Java, em Python `and` e `or` **não retornam necessariamente `True`/`False`**. Eles retornam **um dos operandos**: o último que precisou ser avaliado.

| Expressão | Regra | Resultado |
|---|---|---|
| `A or B` | Retorna `A` se `A` for truthy. Senão, retorna `B` | `0 or "padrão"` → `"padrão"` |
| `A and B` | Retorna `A` se `A` for falsy. Senão, retorna `B` | `5 and 7` → `7` |

```python
assert (0 or "padrão") == "padrão"
assert ("" and "x") == ""
assert (5 and 7) == 7
assert (None or 0 or []) == []          # nenhum truthy: retorna o último
```

### 8.1 Uso comum: valor padrão

```python
nome_digitado = ""
nome = nome_digitado or "Visitante"
assert nome == "Visitante"
```

**Cuidado:** `x or padrao` troca **qualquer** falsy pelo padrão, inclusive valores válidos como `0`:

```python
desconto_informado = 0
desconto = desconto_informado or 10          # defeito: 0% era um valor válido
assert desconto == 10

desconto = 10 if desconto_informado is None else desconto_informado   # só troca quando não informado
assert desconto == 0
```

---

## 9. Correção das anotações e do material da DIO

### 9.1 Anotações

| Anotação | Situação | Correção |
|---|---|---|
| `saldo => saque` | ❌ Sintaxe | `=>` não existe em Python (`SyntaxError`). O operador é **`>=`**. Regra para lembrar: o sinal `=` vem **depois**, como se lê: "maior **ou igual**" |
| "Saque precisa ser **menor que** saldo" | ⚠️ Impreciso | O código `saldo >= saque` aceita saque **igual** ao saldo. "Menor que" seria `saque < saldo` |
| "e **maior** que o limite", com o código `saque <= limite` | ❌ Contradição | O texto diz "maior", mas o código diz "menor ou igual". Na aula, `limite` é o **valor máximo por saque**, então a regra correta é: o saque deve ser **menor ou igual** ao limite (`saque <= limite`) |
| `saldo => daque or saque <= limite` | Sintaxe e digitação | `saldo >= saque or saque <= limite`. E, como regra de saque, o `or` aprovaria um saque acima do limite (seção 3.2) |
| "`!=` ele inverte as informações" | ❌ Operador trocado | Quem inverte é **`not`**. `!=` é um operador de **comparação**: pergunta se dois valores são **diferentes** (seção 4.1) |
| "1 > 2? Não = false. Em not fica: um not maior que o dois. Sim = true" | ✅ Raciocínio certo | Escrita em Python: `not 1 > 2` → `True`. Leitura: "não é verdade que 1 é maior que 2" |
| `not 1000 > 1500` | ✅ | `True` |
| Resultados com `saldo = 1000`, `saque = 200`, `limite = 100` | Completado | Com `and`: **`False`** (passou do limite). Com `or`: **`True`** |

### 9.2 Material da DIO (`00 - Fundamentos/operadores_logicos.py`)

O código da aula está correto: os três `print` de expressões dão `True`, conferido com `assert` na seção 5.1. Dois pontos didáticos:

| Ponto | Comentário |
|---|---|
| `exp` sem parênteses misturando `and` e `or` | Funciona pela precedência, mas a própria aula mostra a evolução para `exp_2` (parênteses) e `exp_3` (variáveis nomeadas). `exp_3` é a forma recomendada |
| Os valores da aula (`saque = 250`, `limite = 200`) são diferentes dos das anotações (`200` e `100`) | Os dois conjuntos foram usados neste guia: seção 3 (anotações) e seção 5.1 (aula) |

---

## 10. Testando regras com várias condições

Uma regra com várias condições esconde defeitos em combinações que ninguém testou. Três técnicas ajudam a escolher os casos.

### 10.1 Tabela de decisão

Lista as combinações das condições e o resultado esperado de cada uma. Para `saque_permitido` (seção 3.3):

| Caso | Valor positivo? | Tem saldo? | Dentro do limite? | Esperado | Entrada (`saldo`, `saque`, `limite`) |
|---|---|---|---|---|---|
| 1 | ✅ | ✅ | ✅ | Permitido | `1000, 100, 100` |
| 2 | ✅ | ✅ | ❌ | Negado | `1000, 200, 100` |
| 3 | ✅ | ❌ | ✅ | Negado | `50, 100, 100` |
| 4 | ✅ | ❌ | ❌ | Negado | `50, 200, 100` |
| 5 | ❌ | ✅ | ✅ | Negado | `1000, 0, 100` |

```python
casos = [
    ((1000, 100, 100), True),
    ((1000, 200, 100), False),
    ((50, 100, 100), False),
    ((50, 200, 100), False),
    ((1000, 0, 100), False),
]

for entrada, esperado in casos:
    obtido = saque_permitido(*entrada)
    assert obtido is esperado, f"saque_permitido{entrada} = {obtido}, esperado {esperado}"
```

### 10.2 Cada condição decide sozinha pelo menos uma vez

Com `and`, os casos mais importantes são aqueles em que **só uma** condição é falsa: os casos 2, 3 e 5 da tabela. Eles provam que **cada condição**, sozinha, consegue negar o saque.

Se uma condição fosse esquecida no código (por exemplo, `saque <= limite` removido), o caso 2 seria o **único** a falhar. Sem ele, o defeito passaria despercebido. Essa ideia, de mostrar que cada condição afeta o resultado de forma independente, é a base do critério de cobertura **MC/DC** (*Modified Condition/Decision Coverage*), exigido em software de aviação.

### 10.3 Valores-limite nas comparações

Cada `>=` ou `<=` tem uma fronteira. Teste o valor **na** fronteira e os vizinhos imediatos:

```python
# Fronteira do limite (100): 99, 100 e 101
assert saque_permitido(1000, 99, 100) is True
assert saque_permitido(1000, 100, 100) is True     # <= inclui o próprio limite
assert saque_permitido(1000, 101, 100) is False

# Fronteira do saldo (saque = saldo)
assert saque_permitido(100, 100, 100) is True      # >= permite sacar tudo
assert saque_permitido(99, 100, 100) is False
```

Trocar `<=` por `<` é um dos defeitos mais comuns, e só o caso **exatamente na fronteira** o detecta.

---

## 11. Comparação com Java

| Python | Java | Observação |
|---|---|---|
| `and` | `&&` | Os dois fazem curto-circuito |
| `or` | `\|\|` | Os dois fazem curto-circuito |
| `not` | `!` | — |
| `!=` | `!=` | Igual nas duas: compara valores diferentes |
| `>=` / `<=` | `>=` / `<=` | Igual. `=>` não existe em nenhuma das duas (em Java, `->` é para lambdas) |
| `and`/`or` retornam **um dos operandos** | `&&`/`\|\|` retornam sempre `boolean` | `0 or "padrão"` não compila em Java |
| Qualquer valor é truthy/falsy | Só `boolean` pode ser condição | `if (lista)` não compila em Java. Usa-se `if (!lista.isEmpty())` |
| `0 < x <= 100` (encadeada) | `0 < x && x <= 100` | Java não tem comparação encadeada |
| `&` / `\|` são operadores **bit a bit** (sem curto-circuito) | `&` / `\|` com `boolean`: lógicos **sem** curto-circuito | Em Python, `5 & 3` → `1`, enquanto `5 and 3` → `3`. Não troque um pelo outro |

---

## 12. Tabela-resumo

| Conceito | Em Python | Ponto-chave |
|---|---|---|
| E | `A and B` | `True` só se todos forem `True` |
| OU | `A or B` | `True` se pelo menos um for `True` |
| NÃO | `not A` | Inverte. Não confundir com `!=` (diferente) |
| Maior ou igual | `>=` | `=>` não existe |
| Precedência | `not` > `and` > `or` | Use parênteses ou variáveis nomeadas |
| Faixa | `0 < x <= 100` | Comparação encadeada |
| Curto-circuito | `and` para no primeiro falso. `or` para no primeiro verdadeiro | Condição de proteção primeiro |
| Truthy / falsy | `0`, `""`, `[]`, `None` são falsos | `"0"` e `"False"` são verdadeiros |
| Retorno de `and` / `or` | Um dos operandos | `x or padrao` troca até o `0` válido |
| De Morgan | `not (A and B)` = `not A or not B` | Para escrever a regra de recusa |
| Testes | Tabela de decisão + uma condição falsa por vez + valores-limite | Detecta condição esquecida e `<=` trocado por `<` |

---

## Fontes

- Operações booleanas, referência da linguagem (português): <https://docs.python.org/pt-br/3/reference/expressions.html#boolean-operations>
- Teste do valor verdade (truthy/falsy) (português): <https://docs.python.org/pt-br/3/library/stdtypes.html#truth-value-testing>
- Precedência de operadores (português): <https://docs.python.org/pt-br/3/reference/expressions.html#operator-precedence>
- Comparações encadeadas (português): <https://docs.python.org/pt-br/3/reference/expressions.html#comparisons>
- Repositório de aulas da DIO, `00 - Fundamentos/operadores_logicos.py`: <https://github.com/digitalinnovationone/trilha-python-dio>