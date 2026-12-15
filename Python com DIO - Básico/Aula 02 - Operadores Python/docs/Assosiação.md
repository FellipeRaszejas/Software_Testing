# Operadores de Associação em Python

Este guia explica os operadores de associação (*membership operators*) `in` e `not in`. Ele mostra:

- como cada tipo de coleção responde à pergunta "isto está aqui?";
- por que a velocidade muda tanto entre lista e conjunto;
- os casos que surpreendem;
- como esses operadores aparecem em testes.

## Sumário

1. [O que são](#1-o-que-são)
2. [Exemplo da aula](#2-exemplo-da-aula)
3. [Como o in funciona em cada tipo](#3-como-o-in-funciona-em-cada-tipo)
4. [Desempenho: lista × conjunto](#4-desempenho-lista--conjunto)
5. [Casos que surpreendem](#5-casos-que-surpreendem)
6. [Como o Python decide: __contains__](#6-como-o-python-decide-__contains__)
7. [Correção das anotações](#7-correção-das-anotações)
8. [Operadores de associação em testes](#8-operadores-de-associação-em-testes)
9. [Comparação com Java](#9-comparação-com-java)
10. [Tabela-resumo](#10-tabela-resumo)

> Todos os resultados mostrados foram conferidos no Python 3.13. Os blocos de código podem ser rodados na ordem, num terminal (`python`) ou num arquivo `.py`.

---

## 1. O que são

**Operadores de associação** verificam se um valor **faz parte** de uma coleção (lista, tupla, conjunto, dicionário) ou de um texto. O resultado é sempre `True` ou `False`.

| Operador | Pergunta | Exemplo | Resultado |
|---|---|---|---|
| `in` | "Está dentro?" | `"java" in ["java", "React"]` | `True` |
| `not in` | "Não está dentro?" | `"Python" not in ["java", "React"]` | `True` |

**Exemplo cotidiano:** a lista de convidados na portaria de uma festa. O segurança não precisa saber em que posição o seu nome está, só **se está** na lista. `in` é "está na lista?", e `not in` é "não está na lista?".

---

## 2. Exemplo da aula

```python
curso = "Python"                          # str (texto)
cursos = ["Laravel", "Java", "React"]     # list (lista)

assert ("Python" in curso) is True        # o texto "Python" contém "Python"
assert ("Python" in cursos) is False      # nenhum elemento da lista é "Python"
assert ("Python" not in curso) is False
assert ("Python" not in cursos) is True
```

| Expressão | Resultado | Por quê |
|---|---|---|
| `"Python" in curso` | `True` | `curso` é um **texto**, e o `in` procura um **trecho** dentro dele |
| `"Python" in cursos` | `False` | `cursos` é uma **lista**, e o `in` procura um **elemento igual** a `"Python"` |
| `"Python" not in curso` | `False` | O oposto de `True` |
| `"Python" not in cursos` | `True` | O oposto de `False` |

**O ponto central:** a mesma expressão `x in y` faz perguntas diferentes conforme o **tipo de `y`**:

```python
assert "Py" in "Python"              # texto: "Py" é um trecho de "Python"
assert "Py" not in ["Python"]        # lista: nenhum elemento é exatamente "Py"
```

---

## 3. Como o in funciona em cada tipo

| Tipo de `y` | O que `x in y` verifica | Exemplo `True` | Exemplo `False` |
|---|---|---|---|
| `str` | Se `x` é um **trecho** (*substring*) de `y` | `"tho" in "Python"` | `"python" in "Python"` (maiúscula) |
| `list` / `tuple` | Se algum elemento é **igual** (`==`) a `x` | `"Java" in ["Java", "Go"]` | `"Jav" in ["Java"]` |
| `set` | Se `x` está no conjunto (busca por **hash**) | `3 in {1, 2, 3}` | `4 in {1, 2, 3}` |
| `dict` | Se `x` é uma **chave** (não um valor) | `"python" in {"python": 10}` | `10 in {"python": 10}` |
| `range` | Se `x` está no intervalo (cálculo direto, sem percorrer) | `500 in range(1000)` | `1000 in range(1000)` |

### 3.1 Dicionário: chave, valor ou par

```python
notas = {"python": 10, "java": 8}

assert "python" in notas                 # procura nas CHAVES
assert 10 not in notas                   # 10 é valor, não chave
assert 10 in notas.values()              # procura nos valores
assert ("java", 8) in notas.items()      # procura o par (chave, valor)
```

### 3.2 Texto: maiúsculas, minúsculas e espaços

```python
curso = "Python"

assert "python" not in curso                   # diferencia maiúsculas de minúsculas
assert "python" in curso.lower()               # normalizar antes de comparar
assert "Python " not in curso                  # espaço extra também conta

linguagens = ["Laravel", "Java", "React"]
assert "java" not in linguagens
assert "java" in [nome.lower() for nome in linguagens]   # normaliza a lista inteira
```

`casefold()` é uma versão mais completa de `lower()` para comparações sem diferenciar maiúsculas. Ela trata casos de outros idiomas, como o `ß` alemão, que vira `ss`.

---

## 4. Desempenho: lista × conjunto

| Coleção | Como procura | Custo | Analogia |
|---|---|---|---|
| `list`, `tuple`, `str` | Compara **um por um**, do início até achar (busca linear) | Cresce com o tamanho: **O(n)** | Procurar um nome numa lista de papel, linha por linha |
| `set`, chaves de `dict` | Calcula o **hash** do valor e vai direto à posição | Praticamente constante: **O(1)** em média | Ir direto a uma gaveta etiquetada no arquivo |

**Notação O (*Big O*):** descreve como o tempo cresce conforme a quantidade de dados. O(n) significa que, com o dobro de itens, a busca leva cerca do dobro do tempo. O(1) significa que o tempo praticamente não muda.

**Hash:** um número calculado a partir do valor, que indica em qual "gaveta" ele deve ficar. É por isso que `set` e `dict` encontram um item sem percorrer os outros.

Medição real, procurando o último de 1 milhão de números (Python 3.13):

| Busca | Tempo médio |
|---|---|
| `999_999 in lista` | ~4,5 ms |
| `999_999 in conjunto` | ~0,00006 ms (56 ns) |

```python
import timeit

lista = list(range(1_000_000))
conjunto = set(lista)

tempo_lista = timeit.timeit(lambda: 999_999 in lista, number=20)
tempo_conjunto = timeit.timeit(lambda: 999_999 in conjunto, number=20)
assert tempo_conjunto < tempo_lista
```

> Os valores exatos variam com a máquina. A proporção (milhares de vezes mais rápido) se mantém.

**Recomendação:** quando o programa faz **muitas** verificações de pertencimento numa coleção **grande**, converta para `set` uma vez e reutilize. Para poucos itens, ou para uma verificação única, a lista é suficiente: converter também tem custo.

---

## 5. Casos que surpreendem

### 5.1 Texto vazio sempre está contido

```python
assert "" in "Python"
assert "" in ""
```

Um texto vazio é trecho de qualquer texto. Num validador do tipo `if termo in descricao:`, um termo vazio vindo de um formulário passa sempre. Teste esse caso.

### 5.2 `1` e `True` são iguais para o `in`

```python
assert 1 in [True]          # True == 1
assert 0 in [False]         # False == 0
assert 1.0 in [1]           # 1.0 == 1
assert None not in [0, ""]  # None não é igual a 0 nem a ""
```

O `in` usa `==`, e em Python `True == 1` e `False == 0`, porque `bool` é subclasse de `int`. Numa lista com valores mistos, isso pode gerar um falso positivo.

### 5.3 Listas aninhadas: o in não entra nos níveis internos

```python
turmas = [["Java", "Go"], ["Python"]]

assert "Java" not in turmas                   # os elementos de turmas são listas
assert ["Java", "Go"] in turmas               # procura a lista inteira
assert any("Java" in turma for turma in turmas)   # procurar dentro de cada uma
```

### 5.4 Geradores e iteradores são consumidos

```python
gerador = (n for n in [1, 2, 3])

assert 2 in gerador          # percorre até achar o 2...
assert list(gerador) == [3]  # ...e o 1 e o 2 já foram consumidos
```

O `in` num iterador **avança** o iterador, assim como um `for` (ver o guia [Iteradores](../iteradores-python/iteradores.md)). Uma segunda verificação parte de onde a primeira parou.

### 5.5 Tipos incompatíveis lançam TypeError

| Expressão | Erro |
|---|---|
| `1 in "abc"` | `TypeError: 'in <string>' requires string as left operand, not int` |
| `1 in 5` | `TypeError: argument of type 'int' is not iterable` |
| `[1] in {1}` | `TypeError: unhashable type: 'list'` (listas não têm hash e não podem ser procuradas num `set`) |

### 5.6 Precedência: `not x in y` funciona, mas prefira `not in`

```python
assert (not "a" in "abc") == ("a" not in "abc")   # mesmo resultado
```

`not x in y` é lido como `not (x in y)`. Funciona, mas o guia de estilo PEP 8 recomenda `x not in y`, que fica mais claro.

---

## 6. Como o Python decide: __contains__

Ao avaliar `x in y`, o Python tenta, nesta ordem:

| Passo | Se `y` tem... | O Python faz |
|---|---|---|
| 1 | `__contains__` | Chama `y.__contains__(x)` |
| 2 | `__iter__` | Percorre `y` e compara cada item com `x` usando `==` |
| 3 | Nenhum dos dois | Lança `TypeError: argument of type ... is not iterable` |

Uma classe própria pode definir o que "estar dentro" significa:

```python
class FaixaEtaria:
    def __init__(self, minimo, maximo):
        self.minimo = minimo
        self.maximo = maximo

    def __contains__(self, idade):
        return self.minimo <= idade <= self.maximo


adulto = FaixaEtaria(18, 59)

assert 18 in adulto           # valor-limite inferior
assert 59 in adulto           # valor-limite superior
assert 17 not in adulto
assert 60 not in adulto
```

`not in` não precisa de método próprio: o Python calcula `not (x in y)`.

---

## 7. Correção das anotações

| Anotação | Situação | Correção |
|---|---|---|
| "operadores de assosiação" | Ortografia | Associação |
| "array (vetor)" | ⚠️ Termo | Em Python, `[...]` cria uma **lista** (`list`), e não um *array*. Os dois termos não são sinônimos em Python: veja a tabela abaixo |
| `"laraverl"` | Ortografia | `"Laravel"`. Num teste real, um erro de digitação na massa de dados faz o `in` dar `False`, e o teste falha pelo motivo errado |
| `curso = "Python"` e `"Python" in curso` | ✅ Correto, mas merece nota | Dá `True` porque `curso` é texto, e o `in` procura um trecho. Não é a mesma pergunta que `in cursos` |
| Resultados implícitos das 4 linhas | ✅ | `True`, `False`, `False`, `True` (seção 2) |

### 7.1 Lista × array em Python

| | `list` | `array.array` (módulo `array`) | `numpy.ndarray` (biblioteca externa) |
|---|---|---|---|
| Criação | `[1, "a", 2.5]` | `array("i", [1, 2, 3])` | `np.array([1, 2, 3])` |
| Tipos dos elementos | Qualquer, misturados | Um único tipo numérico | Um único tipo (normalmente numérico) |
| Tamanho | Muda livremente | Muda livremente | Fixo na criação |
| Uso típico | Uso geral | Muitos números, economizando memória | Cálculo científico, ciência de dados |
| Equivalente em Java | `ArrayList<Object>` | `int[]` (mais próximo) | — |

No dia a dia em Python, o termo correto para `["Laravel", "Java", "React"]` é **lista**. "Array" é o termo de Java, JavaScript e C, e em Python designa os outros dois tipos da tabela.

---

## 8. Operadores de associação em testes

### 8.1 Usos comuns

| Verificação | Exemplo |
|---|---|
| Mensagem contém um trecho | `assert "senha inválida" in resposta.lower()` |
| Status está entre os aceitos | `assert status in {200, 201, 204}` |
| Campo obrigatório presente no JSON | `assert "id" in corpo` |
| Campo sensível ausente | `assert "senha" not in corpo` |
| Valor está numa lista permitida (validação) | `assert perfil in PERFIS_VALIDOS` |
| Item aparece no relatório | `assert "Pedido 123" in relatorio` |

### 8.2 Exemplo: validar a resposta de uma API

```python
resposta = {"id": 7, "nome": "Ana", "perfil": "admin", "status": 201}

PERFIS_VALIDOS = {"admin", "editor", "leitor"}
CAMPOS_OBRIGATORIOS = {"id", "nome", "perfil"}
CAMPOS_PROIBIDOS = {"senha", "token"}

assert resposta["status"] in {200, 201}
assert resposta["perfil"] in PERFIS_VALIDOS
assert all(campo in resposta for campo in CAMPOS_OBRIGATORIOS)
assert all(campo not in resposta for campo in CAMPOS_PROIBIDOS)   # segurança: não vazar dados
```

### 8.3 Cuidados

| Risco | Exemplo | Melhor |
|---|---|---|
| Trecho curto demais gera falso positivo | `assert "erro" in log` passa com `"sem erro"` | Procurar a mensagem completa ou usar um padrão mais específico |
| Maiúsculas fazem o teste falhar sem defeito | `"Senha inválida"` × `"senha inválida"` | Normalizar os dois lados com `.lower()` ou `.casefold()`, se o requisito não exigir as maiúsculas |
| Mensagem de falha pouco útil | `assert x in lista` falha só com `AssertionError` | `assert x in lista, f"{x!r} não encontrado em {lista!r}"` (o `pytest` já mostra os dois lados automaticamente) |
| Texto vazio sempre passa | `"" in qualquer_texto` | Testar também a entrada vazia (seção 5.1) |

---

## 9. Comparação com Java

| Python | Java |
|---|---|
| `"Py" in "Python"` | `"Python".contains("Py")` |
| `"Java" in lista` | `lista.contains("Java")` |
| `3 in conjunto` | `conjunto.contains(3)` |
| `"chave" in dicionario` | `mapa.containsKey("chave")` |
| `10 in dicionario.values()` | `mapa.containsValue(10)` |
| `x not in y` | `!y.contains(x)` |
| `in` usa `==` (valor) | `contains` usa `equals()` (valor) |
| Funciona com qualquer coleção, por `__contains__` ou `__iter__` | Cada classe precisa implementar o método `contains` |
| Arrays: `x in [1, 2, 3]` | Arrays nativos não têm `contains`: `Arrays.asList(arr).contains(x)` ou um laço |

---

## 10. Tabela-resumo

| Conceito | Em Python | Ponto-chave |
|---|---|---|
| Está contido | `x in y` | Retorna `True` ou `False` |
| Não está contido | `x not in y` | Preferível a `not x in y` |
| Em texto | `"tho" in "Python"` | Procura um **trecho**. Diferencia maiúsculas |
| Em lista ou tupla | `"Java" in ["Java"]` | Procura um **elemento igual** (`==`). Busca linear O(n) |
| Em conjunto | `3 in {1, 2, 3}` | Busca por hash, O(1). Ideal para muitas verificações |
| Em dicionário | `"chave" in d` | Procura nas **chaves**. Use `.values()` / `.items()` para os outros |
| Texto vazio | `"" in "abc"` | Sempre `True` |
| `1` e `True` | `1 in [True]` | `True`, porque `True == 1` |
| Iterador | `2 in gerador` | Consome o iterador |
| Classe própria | `__contains__` | Define o que "estar dentro" significa |

---

## Fontes

- Operadores de teste de pertinência, referência da linguagem (português): <https://docs.python.org/pt-br/3/reference/expressions.html#membership-test-operations>
- Complexidade das operações em coleções (wiki oficial do Python): <https://wiki.python.org/moin/TimeComplexity>
- Módulo `array` (português): <https://docs.python.org/pt-br/3/library/array.html>
- PEP 8, recomendação de `not in`: <https://peps.python.org/pep-0008/#programming-recommendations>
- Repositório de aulas da DIO: <https://github.com/digitalinnovationone/trilha-python-dio>